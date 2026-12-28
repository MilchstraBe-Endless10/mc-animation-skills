"""Validate a single film's reviewed intervals against source PTS before recording.

The reviewer supplies all eight fields, a continuous description and edit advice.
This script cannot assess whether the notes or visual interpretations are correct.
"""
import argparse
from bisect import bisect_left
from collections import defaultdict
import csv
from fractions import Fraction
from pathlib import Path

from atlas import ROOT, INDEX, FIELDS, read, rows

REF = ROOT / "references"
NOTE = ["编号", *FIELDS[3:], "连续画面记录", "剪接建议"]


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def write_csv(path, headers, records):
    with path.open("w", newline="", encoding="utf8") as f:
        csv.writer(f, lineterminator="\n").writerows([headers, *records])


def review(source, key, notes, folders, apply):
    import av
    meta = next((m for m in read(INDEX/"index.csv") if m["编号"] == key), None)
    require(meta is not None, f"unknown media key {key}")
    source_path = source/(meta["媒体"]+".mp4")
    require(source_path.is_file(), f"missing media {source_path}")
    base = {r["编号"]:r for r in rows(INDEX/key)}
    checked = REF/"checked"/(key+".csv")
    previous = {r["编号"]:r for r in read(checked)}
    receipts = list(read(REF/"continuous.csv"))
    done = {r["编号"] for r in receipts}
    selected = list(read(notes))
    ids = {r["编号"] for r in selected}
    require(ids and len(ids)==len(selected) and ids<=base.keys() and not ids & done,
            "missing, duplicate, foreign or already recorded window")
    for r in selected:
        require(list(r)==NOTE and all(v and v.strip() for v in r.values()), r["编号"])
    groups = defaultdict(list)
    for folder in folders:
        for f in read(folder/"frames.csv"):
            require((folder/f["page"]).is_file(), f["page"])
            groups[f["id"]].append(f)
    require(ids==groups.keys(), "notes and displayed intervals differ")
    with av.open(str(source_path)) as stream:
        s = stream.streams.video[0]
        scale = s.time_base
        pts = sorted(pkt.pts for pkt in stream.demux(s) if pkt.pts is not None)
    times = [float(t*scale) for t in pts]
    require(len(set(pts))==len(pts), "duplicate source PTS")
    existing = defaultdict(list)
    for r in read(REF/"frame_pts.csv"):
        if r["编号"] in base:
            require(Fraction(r["时基"])==scale, "version mismatch")
            existing[r["编号"]].append(int(r["PTS"]))
    for sid, row in base.items():
        if sid not in ids and sid not in done:
            continue
        a = bisect_left(times, float(row["起秒"])-1e-6)
        b = bisect_left(times, float(row["止秒"])-1e-6)
        require(b>a,sid)
        if sid in done:
            require(existing[sid]==pts[a:b], sid+" old PTS gap")
            continue
        frames = groups[sid]
        require([int(f["pts"]) for f in frames]==pts[a:b], sid+" missing or reordered frame")
        for f,t in zip(frames,times[a:b]):
            require(Fraction(f["time_base"])==scale and abs(float(f["seconds"])-t)<1e-6,sid)
        bounds = [f"{times[a-1]:.7f}" if a else "-",
                  f"{times[a]:.7f} {times[b-1]:.7f}",
                  f"{times[b]:.7f}" if b<len(pts) else "-"]
        if sid in previous:
            old = previous[sid]
            require(set(old["窗内PTS"].split())<={f["seconds"] for f in frames}, sid)
            bounds[1] = old["窗内PTS"]
        previous[sid] = dict(zip(["编号",*FIELDS[:3]], [sid,*bounds]))
    for r in selected:
        sid = r["编号"]
        previous[sid].update({k:r[k] for k in FIELDS[3:]})
        g = groups[sid]
        receipts.append(dict(zip(receipts[0], [sid,g[0]["seconds"],g[-1]["seconds"],
                            len(g),r["连续画面记录"],r["剪接建议"]])))
    if len((ids|done)&base.keys())==len(base):
        total = sum(len(groups.get(k,existing.get(k,()))) for k in base)
        require(total==len(pts), "source coverage gap")
        print("Full PTS coverage",key,total)
    print("Validated",len(ids),"windows,",sum(map(len,groups.values())),"new frames")
    if not apply:
        return
    write_csv(checked, ["编号",*FIELDS], ([r[k] for k in ["编号",*FIELDS]]
              for _,r in sorted(previous.items())))
    write_csv(REF/"continuous.csv",list(receipts[0]),
              (r.values() for r in sorted(receipts,key=lambda r:r["编号"])))
    with (REF/"frame_pts.csv").open("a",newline="",encoding="utf8") as f:
        w = csv.writer(f,lineterminator="\n")
        for sid in sorted(groups):
            for frame in groups[sid]:
                w.writerow([frame[k] for k in ("id","pts","time_base","seconds","page","row","col")])
    refresh()


def refresh():
    seq = {r["编号"]:r for r in read(REF/"continuous.csv")}
    stats, queue, works = [], [], defaultdict(list)
    for meta in read(INDEX/"index.csv"):
        key = meta["编号"]
        table = list(rows(INDEX/key))
        seen = {r["编号"] for r in read(REF/"checked"/(key+".csv"))}
        pending = [r for r in table if r["编号"] not in seq]
        works[key[:3]].append(not pending)
        for r in table:
            if r["姿态候选"]!="动作待核":
                continue
            k = r["编号"]
            level = "连续缩帧" if k in seq else "多点抽看" if k in seen else "本轮未看"
            queue.append([k,r["起秒"],r["止秒"],level])
        first = pending[0]["编号"] if pending else "已覆盖片尾"
        frames = sum(int(seq[r["编号"]]["解码帧数"]) for r in table if r["编号"] in seq)
        stats.append(f"| [{key} {meta['作品']}](checked/{key}.csv) | {len(table)} | "
                     f"{len(table)-len(pending)} | {frames} | {first} |")
    require(len(queue)==8536, "original queue changed")
    write_csv(REF/"queue.csv",["编号","起秒","止秒","复看范围"],queue)
    unseen = sum(q[-1]=="本轮未看" for q in queue)
    partial = sum(q[-1]=="多点抽看" for q in queue)
    covered = sum(all(flags) for flags in works.values())
    lines = ["# 逐片连续画面进度","",
             f"从片头到片尾均有连续缩帧记录的作品为 **{covered}/20**。W07 两条时间轴分别检查。",
             f"全库 13,041 个候选区间有 {len(seq):,} 个连续记录，合计 {sum(int(r['解码帧数']) for r in seq.values()):,} 帧。",
             f"原 8,536 条动作待核项中，{len(queue)-unseen-partial:,} 条已有连续记录，"
             f"{partial:,} 条仅有旧抽点，{unseen:,} 条尚无本套画面记录。仍需连续核对 **{unseen+partial:,}** 条。","",
             "按片名查八项分析。结合[连续画面与剪接建议](continuous.csv)看同一编号的前后动作。"
             "计数按候选区间，跨镜与过切仍需按画面判断。缩帧覆盖仅限画面，声音、细小文字与作者本意另行核实。","",
             "| 作品 | 候选 | 连续区间 | 已看缩帧 | 首个缺口 |","|---|---:|---:|---:|---|",*stats]
    (REF/"progress.md").write_text("\n".join(lines)+"\n",encoding="utf8")


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source",type=Path)
    parser.add_argument("key")
    parser.add_argument("notes",type=Path)
    parser.add_argument("folders",type=Path,nargs="+")
    parser.add_argument("--apply",action="store_true")
    try:
        review(**vars(parser.parse_args()))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))

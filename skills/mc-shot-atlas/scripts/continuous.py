"""Make ordered local pages of every decoded image in a candidate range."""
import argparse
import csv
from pathlib import Path

import av
import numpy as np
from atlas import INDEX, read, rows
from sequence import save


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument("dest", type=Path)
    p.add_argument("work")
    p.add_argument("first", type=int)
    p.add_argument("last", type=int)
    p.add_argument("--width", type=int, default=224)
    args = p.parse_args()
    meta = next((m for m in read(INDEX/"index.csv") if m["编号"] == args.work), None)
    if not meta:
        p.error("unknown media key")
    if args.width < 128 or args.width % 32:
        p.error("width must be divisible by 32 and >=128")
    table = list(rows(INDEX/args.work))
    if not 1 <= args.first <= args.last <= len(table):
        p.error("bad interval")
    start = float(table[args.first-1]["起秒"])
    end = float(table[args.last-1]["止秒"])
    width = args.width
    height = width*9//16
    columns = max(1, 1600//width)
    lines = max(1, 1040//height)
    capacity = lines*columns
    idx, n = args.first-1, 0
    out = args.dest / f"{args.work}_{args.first}_{args.last}"
    path = args.source / (meta["媒体"]+".mp4")
    if not path.is_file():
        p.error(str(path))
    with av.open(str(path)) as video:
        stream = video.streams.video[0]
        stream.thread_count = 2
        video.seek(max(0, int((start-.12)/stream.time_base)), stream=stream)
        out.mkdir(parents=True, exist_ok=False)
        with (out/"frames.csv").open("x", encoding="utf8", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["id","pts","time_base","seconds","page","row","col"])
            for frame in video.decode(stream):
                if frame.time < start-1e-6:
                    continue
                if frame.time >= end-1e-6:
                    break
                while frame.time >= float(table[idx]["止秒"])-1e-6:
                    idx += 1
                if n % capacity == 0:
                    img = np.zeros((lines*height,columns*width,3),dtype=np.uint8)
                    page = f"{1+n//capacity:03}.jpg"
                row, col = divmod(n % capacity,columns)
                img[row*height:(row+1)*height,col*width:(col+1)*width] = frame.reformat(
                    width=width,height=height,format="rgb24").to_ndarray()
                writer.writerow([table[idx]["编号"],frame.pts,str(frame.time_base),
                                 f"{frame.time:.7f}",page,row+1,col+1])
                n += 1
                if n%capacity == 0:
                    save(out/page,img)
            if n%capacity:
                save(out/page,img[:(row+1)*height])
    if not n or idx != args.last-1:
        raise ValueError("incomplete decode")
    print(out.name, n, page)


if __name__ == "__main__":
    main()

# 脚本验收 · 《空白任务》

- **项目目录**：`projects/original-sandbox/`
- **当前阶段**：`SCRIPT_DEVELOPMENT`
- **验收日期**：2026-12-28
- **固定 main 提交**：`2eb90c3958670bb79f65eee688b7ae769ef85756`
- **任务书分支提交**：`d051cbe3fc2f97c5037e0e8bf37699b29a43405c`（`docs/mc-animation-execution-prompt-20261228`）
- **工作分支**：`script/mc-animation-original-20261228`
- **第一轮审查提交**：`9679c22749e862013e87b4998fa4876a0c867291`
- **本轮修复提交**：`aafa54f2b4bf42c9dbc2150c3ddba9c2ea90fee1`（修复 SCRIPT-001–018）
- **前一轮最终提交**：`6a6a3ce5c96d4ef1a2e9250ca6038daadb12ba2a`（修复 SCRIPT-019–025 并定稿验收）
- **本次独立审查修复提交**：`9fd0f9d5e7a28e904c473dfd2d0974b3a3925a77`（修复 SCRIPT-026–028；最终 SHA 以本次报告回读为准）

## 三层状态

| 层 | 状态 | 依据 |
|---|---|---|
| 参考研究 | `REFERENCE_RESEARCH_COMPLETE` | 20/20 画面连续覆盖、13,041/13,041 区间、963,444 帧、21 张机器声音卡；`check_visual.py`、`check_atlas.py` PASS。只代表参考层。 |
| 原创脚本 | `SCRIPT_DEVELOPMENT_COMPLETE` | 第一轮审查发现 P0/P1/P2，已全部修复并登记 `SCRIPT-001`–`SCRIPT-018`；第二轮独立审查（212）对 `aafa54f` 复核无 P0/P1，剩余 6 项 P2 已修复并登记 `SCRIPT-019`–`SCRIPT-024`；第二轮 211/200 复核的文档残留已登记 `SCRIPT-025` 并修复；本次独立审查又登记 `SCRIPT-026`–`SCRIPT-028` 并已最小修复；结构/时间/字段回归 PASS。 |
| 原创制作 | `ORIGINAL_PRODUCTION_NOT_STARTED` | 未建模、未搭场景、未做动画、未渲染、未做动态分镜。 |
| 项目总状态 | `PROJECT_COMPLETE=NO` | 原创制作未开始；跨平台维度 `NOT_STARTED`（无抖音源）。 |

## 读取清单

- `docs/MC-ANIMATION-EXECUTION-PROMPT.md`（任务书，阶段 0–9、5.2、6）
- `docs/defects/MC-ANIMATION-DEFECTS.md`（缺陷台账）
- `README.md`、`PROCESS.md`、`STATUS.md`
- `skills/mc-animation-research/SKILL.md`、`skills/mc-shot-atlas/SKILL.md`、`skills/mc-animation-storytelling/SKILL.md`、`skills/mc-animation-production/SKILL.md`
- `skills/mc-animation-storytelling/references/works/W01.md`–`W20.md`
- `skills/mc-animation-storytelling/assets/W01.md`–`W20.md`（练习样例，与参考作品分开）
- `skills/mc-shot-atlas/references/W01-opening.md`、`W14-edit.md`、`W16P1-b01.md`–`b04.md`、`W18P1-b01.md`–`b18.md`、`W19P1-b01.md`/`b02.md`、`W20-edit.md`、`W12P1-b01.md`–`b07.md`、`W17P1-b01.md`–`b07.md`、`W10P1-b01.md`–`b31.md`、`W11P1-b01.md`–`b38.md`
- `templates/story-bible.md`、`templates/episode-outline.md`、`templates/beat-sheet.csv`、`templates/shot-list.csv`、`templates/project.yaml`
- `projects/original-sandbox/` 全部文件（含 `DEFECTS.md`、`evidence/README.md`）

## 阶段 0–9 产物与验收

| 阶段 | 产物 | 验收 | 证据 |
|---|---|---|---|
| 0 用户意图 | `project-intent.md` | PASS | 主题、必须保留、可以变化、禁止出现、成本/工具边界、未决问题 |
| 1 参考功能 | `reference-functions.md`、`must-not-copy.md` | PASS | F01–F10 功能与证据；参考作品与练习样例分开列出不可复制项 |
| 2 标题问题 | `title-candidates.md` | PASS | 4 个候选；选用《空白任务》；观众问题与可见回答 |
| 3 开场缺口 | `opening-gap.md` | PASS | 开场事实、隐藏原因/规则/结果、观众问题、缺口进入因果 |
| 4 因果引擎 | `causal-engine.md` | PASS | 欲望、障碍机制与执行者、选择 A/B 成本、不可逆中点、因果链；进度统一 100%→99% |
| 5 章节接力 | `chapter-relay.md` | PASS | 三章各自改变知识/权力/关系/环境；章末不可回避任务；知情状态按发现顺序 |
| 6 节拍 | `beat-sheet.csv`、`episode-outline.md` | PASS | 19 拍、11 列、时间 00:00–03:03 连续（183 秒）；每拍有状态变化、可见证据、退出问题 |
| 7 镜头意图 | `shot-list.csv` | PASS | 42 镜、15 列；每镜单一故事职责；`framing` 与 `story_job` 分开；进入/退出状态可见；`evidence_level=[创]` |
| 8 反复制 | `anti-copy-review.md` | PASS | 六项测试全部 PASS；换因测试真实替换为「任务电网/总调度师」；无未处理 FAIL |
| 9 脚本验收 | `SCRIPT-ACCEPTANCE.md`、`screenplay.md`、`project.yaml`、`DEFECTS.md` | PASS | 本文件；结构校验 PASS；第一轮 3 份审查报告与第二轮 212 复核已回填；P0/P1/P2 已修复 |

## 结构校验

- `python3 scripts/validate_project.py projects/original-sandbox` → `PASS`（只检查 5 个必需文件、CSV 列数与必需列子集，不证明语义连续性）
- `python3 scripts/check_library.py` → `PASS 20 works / 95 chapters / 530 segments / 80 shot groups`（参考库/模板回归，不是本项目语义校验）
- `python3 scripts/check_visual.py` → `PASS 13041 review records, 13041 continuous reduced windows, 963444 frames, 0 not sampled`
- `python3 scripts/check_atlas.py` → `PASS 21 media, 13041 adjacent windows, 530 beats, search, playback payload and edit/export`
- 自定义 CSV 检查（可复现命令见下）：19 拍、42 镜、时间连续到 183 秒、每拍至少 1 镜、每镜必需字段非空、全部 `[创]`。

```bash
python3 - <<'PY'
import csv
from pathlib import Path
root = Path("projects/original-sandbox")
bs = list(csv.DictReader((root/"beat-sheet.csv").open(encoding="utf-8")))
sl = list(csv.DictReader((root/"shot-list.csv").open(encoding="utf-8")))
def sec(t):
    p = list(map(int, t.split(":")))
    return p[0]*60+p[1] if len(p)==2 else p[0]*3600+p[1]*60+p[2]
prev = 0
for b in bs:
    a, z = b["time_range"].split("-")
    assert sec(a) == prev and sec(z) > sec(a)
    prev = sec(z)
    assert any(b[k].strip() for k in ["new_information","power_change","relationship_change","environment_change"])
    assert b["visible_evidence"].strip() and b["exit_question"].strip()
assert prev == 183
assert len(bs) == 19 and len(sl) == 42
from collections import Counter
c = Counter(s["beat_id"] for s in sl)
assert all(c[b["beat_id"]] >= 1 for b in bs)
for s in sl:
    for k in ["story_job","framing","entry_state","exit_state","effect_recipe","edit_reason"]:
        assert s[k].strip(), (s["shot_id"], k)
assert all(s["evidence_level"] == "[创]" for s in sl)
print("PASS 19 beats / 42 shots / 183 s / every beat has shot / required fields non-empty")
PY
```

## 缺陷与漂移台账

| 编号 | 内容 | 状态 | 验证 |
|---|---|---|---|
| DEF-EXEC-001 | 阶段 8/9 缺少完整门禁字段 | `FIXED` | 任务书结构检查 PASS；`check_library.py` PASS |
| DEF-EXEC-002 | 分支审查 URL 指向 main | `FIXED` | 分支 URL 存在；最新分支回读通过 |
| DRIFT-001 | README 旧进度文字与 20/20 连续覆盖冲突 | `FIXED` | 加历史快照说明；`check_library.py` PASS |
| DRIFT-002 | STATUS 2026-12-21 段仍写旧候选库口径 | `FIXED` | 标题与末句改为历史口径；`check_library.py` PASS |
| DRIFT-003 | README「20 部作品和 20 个原创短片」易误读 | `FIXED` | 链接文字改为「20 部参考作品与 20 个原创练习方案」；`check_library.py` PASS |
| SCRIPT-001–018 | 第一轮审查发现的反复制、数值、连续性、状态、文档问题 | `FIXED` | 详见 `DEFECTS.md`；`validate_project.py`、`check_library.py` PASS |
| SCRIPT-019–024 | 第二轮 212 复核发现的 6 项 P2（S020 重复台词、城边任务卡、S005 任务扣、机位字段、story_job、文档回填） | `FIXED` | 详见 `DEFECTS.md`；`validate_project.py`、`check_library.py` PASS |
| SCRIPT-025 | 第二轮 211/200 复核发现的文档残留（must-not-copy 任务卡、傍晚、种子量词、assets 标题、W20 归属、CSV 断言、P2 状态） | `FIXED` | 详见 `DEFECTS.md`；`validate_project.py`、`check_library.py` PASS |
| SCRIPT-026–028 | 本次独立审查发现的术语漂移、反复制摘要范围残留、B012 任务卡证据未落到 S024/剧本 | `FIXED` | 详见 `DEFECTS.md`；独立 `rg`、CSV/时间/字段回归 PASS |

- 当前未关闭 P0/P1：无。
- 当前未关闭 P2：无（SCRIPT-010–028 已修复；动态分镜阶段如发现新节奏/可读性问题，按阶段 7 重新登记）。

## 第一轮审查记录（5.2 格式）

### 新鲜执行 Agent（Subagent 211）

- **检查项**：阶段 0–9 脚本包复核
- **读取的文件/提交**：HEAD `9679c22749e862013e87b4998fa4876a0c867291`；任务书、`projects/original-sandbox/` 全部 15 个文件、works/W01–W20、W01-opening/W14-edit/W20-edit、anti-copy-checks.md
- **证据位置**：`SCRIPT-ACCEPTANCE.md`、`causal-engine.md`、`anti-copy-review.md`、`shot-list.csv`、`screenplay.md`、`must-not-copy.md`、`project.yaml`
- **结果**：FAIL（第一轮）
- **缺陷编号**：DEF-REVIEW-001（P0）、DEF-REVIEW-002/003/004（P1）、DEF-REVIEW-005–015（P2）
- **严重级别**：P0/P1/P2
- **修复状态**：FIXED（对应 SCRIPT-005/008/015/017/018 等）
- **建议的最小修复**：状态改回 IN_PROGRESS；统一 100%/99%；重跑换因测试；同步剧本与分镜台词/镜头头；修 S019/S020、S028、S024、story_job、知情状态、撤销、种子描述、F02/F08、must-not-copy 归属、校验范围/SHA/evidence_root。

### 独立审查 Agent（Subagent 199）

- **检查项**：阶段 8 反复制与阶段 9 脚本验收独立审查
- **读取的文件/提交**：HEAD `9679c22749e862013e87b4998fa4876a0c867291`；任务书、缺陷台账、项目全部 15 个文件、works/W01/W14/W16/W18/W19/W20、assets/W14/W16/W18/W19/W20、参考卡
- **证据位置**：`anti-copy-review.md`、`must-not-copy.md`、`beat-sheet.csv`、`shot-list.csv`、`screenplay.md`、`SCRIPT-ACCEPTANCE.md`
- **结果**：PARTIAL（第一轮）
- **缺陷编号**：REV-ORIG-001–015（6 P1 / 9 P2）
- **严重级别**：P1/P2
- **修复状态**：FIXED（对应 SCRIPT-001–018）
- **建议的最小修复**：按 works/W01–W20 重写 must-not-copy 与 anti-copy；去 W01 巨树+低机位、W18 两次交付；修进度矛盾、S020 拆镜、空白方块来源、控制台按钮、B019 节奏、状态/提交、evidence_root、F02/F05/F10、S033–S036 空间、S021 倒计时、换因测试。

### 独立审查 Agent（Subagent 200）

- **检查项**：反复制与连续性独立审查
- **读取的文件/提交**：HEAD `9679c22749e862013e87b4998fa4876a0c867291`；任务书、项目全部 15 个文件、works/W01/W14/W16/W18/W19/W20、assets/W01/W13/W14/W16/W18/W19/W20
- **证据位置**：`must-not-copy.md`、`beat-sheet.csv`、`shot-list.csv`、`screenplay.md`、`anti-copy-review.md`、`SCRIPT-ACCEPTANCE.md`
- **结果**：PARTIAL（第一轮）
- **缺陷编号**：REV-B02-01–11（5 P1 / 6 P2）
- **严重级别**：P1/P2
- **修复状态**：FIXED（对应 SCRIPT-002/005/006/007/008/010/011/012/014/016）
- **建议的最小修复**：替换 W20 练习样例「日落」；统一 100%→99%；S020 硬切移到 S019/S020 之间；明确空白方块来源/交接；回填复核；B019 延长到 8 秒；改 S006 构图；补小连续性；统一状态；改任务扣；登记 P2。

## 第二轮复核

### 独立审查 Agent（Subagent 212）

- **检查项**：反复制与连续性第二轮复核
- **读取的文件/提交**：`aafa54f2b4bf42c9dbc2150c3ddba9c2ea90fee1`（第一轮 `9679c22` 对照）；任务书、项目全部文件、`DEFECTS.md`、`evidence/README.md`、works/W01/W02/W03/W10/W11/W12/W14/W16/W17/W18/W19/W20、assets/W01/W14/W16/W18/W19/W20、W01-opening、anti-copy-checks、templates、validate_project.py、check_library.py
- **证据位置**：`anti-copy-review.md` §1–6；`must-not-copy.md` lines 5–43；`shot-list.csv` S006/S014/S018/S029/S036/S039/S041；`beat-sheet.csv` B005/B010/B019；`reference-functions.md` F04；`screenplay.md` S019/S021/S037/S003
- **结果**：PASS（无 P0/P1；6 项 P2 已登记 SCRIPT-019–024 并修复）
- **缺陷编号**：REV-IND-001–006（P2）
- **严重级别**：P2
- **修复状态**：FIXED
- **建议的最小修复**：S020 exit_state 去重复台词；删除城边「旁边插着空白任务卡」或补可见动作；S005 补任务扣；S013/S023/S027 机位改具体位置；S015/S022/S028/S038 story_job 改职责短语；回填 aafa54f 与 P2 状态。以上均已修复。
- **结论**：六项反复制测试全部成立；未发现参考片人物、地点、规则、台词、事件顺序、结尾或视觉签名残留；B019 已从 5 秒延长到 8 秒（总 183 秒）；无旁白可读性已改善；镜头方向无矛盾；无 P0/P1 未关闭。

## 用户待确认问题

1. **时长/画幅/旁白**：本稿按 `[创]` 默认 183 秒（目标 180±15 秒）、16:9、24 fps、无旁白；如需 2 分钟或 4 分钟、竖屏、加旁白，请确认，我会回退阶段 6/7 调整。
2. **B019 节奏**：已从 5 秒延长到 8 秒（总 183 秒）；若希望严格 180 秒，可把 S040 摘任务扣移到 B018 末尾。
3. **是否进入动态分镜**：用户 2026-12-28 已明确「不要进入动画制作」；不启动 `ANIMATIC_IN_PROGRESS`，保持 `ORIGINAL_PRODUCTION_NOT_STARTED`。`ANIMATIC-PLAN.md` 与 G0–G4 报告仅作为文档存档，不执行灰盒、动画或渲染。
4. **分支处理**：当前只提交并推送 `script/mc-animation-original-20261228`，不擅自合并 main 或开 PR；是否需要开 PR 请确认。

## 回退路径

- 标题/开场失败：回退阶段 2 或 3。
- 因果/选择/成本失败：回退阶段 4。
- 章节/节拍失败：回退阶段 5 或 6。
- 镜头连续性/职责失败：回退阶段 7。
- 反复制失败：回退阶段 8。
- 证据或工具缺失：标记 `SCRIPT_DEVELOPMENT_BLOCKED`，保留缺陷并等待补证，不得进入动态分镜或制作。

## 结论

- **脚本验收结果**：`PASS`（第一轮 P0/P1/P2 已修复；第二轮 212 复核无 P0/P1；后续独立复核登记的 SCRIPT-019–028 已全部修复，当前无未关闭 P0/P1/P2）。
- **是否可进入制作**：否。用户 2026-12-28 已明确不进入动画制作；脚本验收不等于制作验收，当前只保留文档/脚本。

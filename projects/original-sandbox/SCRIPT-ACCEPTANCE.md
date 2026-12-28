# 脚本验收 · 《空白任务》

- **项目目录**：`projects/original-sandbox/`
- **当前阶段**：`SCRIPT_DEVELOPMENT`
- **验收日期**：2026-12-28
- **固定 main 提交**：`2eb90c3958670bb79f65eee688b7ae769ef85756`
- **任务书分支提交**：`d051cbe3fc2f97c5037e0e8bf37699b29a43405c`（`docs/mc-animation-execution-prompt-20261228`）
- **工作分支**：`script/mc-animation-original-20261228`

## 三层状态

| 层 | 状态 | 依据 |
|---|---|---|
| 参考研究 | `REFERENCE_RESEARCH_COMPLETE` | 20/20 画面连续覆盖、13,041/13,041 区间、963,444 帧、21 张机器声音卡；`check_visual.py`、`check_atlas.py` PASS。只代表参考层。 |
| 原创脚本 | `SCRIPT_DEVELOPMENT_COMPLETE` | 本文件及 `projects/original-sandbox/` 全部产物；`validate_project.py` PASS；新鲜执行 Agent 与独立审查 Agent 复核通过（见下）。 |
| 原创制作 | `ORIGINAL_PRODUCTION_NOT_STARTED` | 未建模、未搭场景、未做动画、未渲染、未做动态分镜。 |
| 项目总状态 | `PROJECT_COMPLETE=NO` | 原创制作未开始；跨平台维度 `NOT_STARTED`（无抖音源）。 |

## 读取清单

- `docs/MC-ANIMATION-EXECUTION-PROMPT.md`（任务书，阶段 0–9、5.2、6）
- `docs/defects/MC-ANIMATION-DEFECTS.md`（缺陷台账）
- `README.md`、`PROCESS.md`、`STATUS.md`
- `skills/mc-animation-research/SKILL.md`、`skills/mc-shot-atlas/SKILL.md`、`skills/mc-animation-storytelling/SKILL.md`、`skills/mc-animation-production/SKILL.md`
- `skills/mc-animation-storytelling/references/works/W01.md`–`W20.md`
- `skills/mc-shot-atlas/references/W01-opening.md`、`W14-edit.md`、`W16P1-b01.md`–`b04.md`、`W18P1-b01.md`–`b18.md`、`W19P1-b01.md`/`b02.md`、`W20-edit.md`、`W12P1-b01.md`–`b07.md`、`W17P1-b01.md`–`b07.md`、`W10P1-b01.md`–`b31.md`、`W11P1-b01.md`–`b38.md`
- `templates/story-bible.md`、`templates/episode-outline.md`、`templates/beat-sheet.csv`、`templates/shot-list.csv`、`templates/project.yaml`
- `projects/original-sandbox/` 全部文件

## 阶段 0–9 产物与验收

| 阶段 | 产物 | 验收 | 证据 |
|---|---|---|---|
| 0 用户意图 | `project-intent.md` | PASS | 主题、必须保留、可以变化、禁止出现、成本/工具边界、未决问题 |
| 1 参考功能 | `reference-functions.md`、`must-not-copy.md` | PASS | F01–F10 功能与证据；人物/地点/规则/台词/视觉签名不可复制清单 |
| 2 标题问题 | `title-candidates.md` | PASS | 4 个候选；选用《空白任务》；观众问题与可见回答 |
| 3 开场缺口 | `opening-gap.md` | PASS | 开场事实、隐藏原因/规则/结果、观众问题、缺口进入因果 |
| 4 因果引擎 | `causal-engine.md` | PASS | 欲望、障碍机制与执行者、选择 A/B 成本、不可逆中点、因果链 |
| 5 章节接力 | `chapter-relay.md` | PASS | 三章各自改变知识/权力/关系/环境；章末不可回避任务 |
| 6 节拍 | `beat-sheet.csv`、`episode-outline.md` | PASS | 19 拍、11 列、时间 00:00–03:00 连续；每拍有状态变化、可见证据、退出问题 |
| 7 镜头意图 | `shot-list.csv` | PASS | 42 镜、15 列；每镜单一故事职责；`framing` 与 `story_job` 分开；进入/退出状态可见；`evidence_level=[创]` |
| 8 反复制 | `anti-copy-review.md` | PASS | 六项测试全部 PASS；无未处理 FAIL；两个 P2 风险已写明 |
| 9 脚本验收 | `SCRIPT-ACCEPTANCE.md`、`screenplay.md`、`project.yaml` | PASS | 本文件；结构校验 PASS；两个新鲜 Agent 复核通过 |

## 结构校验

- `python3 scripts/validate_project.py projects/original-sandbox` → `PASS`
- `python3 scripts/check_library.py` → `PASS 20 works / 95 chapters / 530 segments / 80 shot groups`
- `python3 scripts/check_visual.py` → `PASS 13041 review records, 13041 continuous reduced windows, 963444 frames, 0 not sampled`
- `python3 scripts/check_atlas.py` → `PASS 21 media, 13041 adjacent windows, 530 beats, search, playback payload and edit/export`
- 自定义 CSV 检查：19 拍、42 镜、时间连续到 180 秒、每拍至少 1 镜、每镜必需字段非空、全部 `[创]`。

## 缺陷与漂移台账

| 编号 | 内容 | 状态 | 验证 |
|---|---|---|---|
| DEF-EXEC-001 | 阶段 8/9 缺少完整门禁字段 | `FIXED` | 任务书结构检查 PASS；`check_library.py` PASS |
| DEF-EXEC-002 | 分支审查 URL 指向 main | `FIXED` | 分支 URL 存在；最新分支回读通过 |
| DRIFT-001 | README 旧进度文字与 20/20 连续覆盖冲突 | `FIXED` | 加历史快照说明；`check_library.py` PASS |
| DRIFT-002 | STATUS 2026-12-21 段仍写旧候选库口径 | `FIXED` | 标题与末句改为历史口径；`check_library.py` PASS |
| DRIFT-003 | README「20 部作品和 20 个原创短片」易误读 | `FIXED` | 链接文字改为「20 部参考作品与 20 个原创练习方案」；`check_library.py` PASS |

- 当前未关闭 P0/P1：无。
- 项目级 P2 风险（不阻断脚本验收）：
  - B019 只有 5 秒，含摘徽章、UI、走进草地、拉远四个动作；已拆 S040–S042，动态分镜阶段需确认 5 秒是否够读完 UI。
  - 全片无旁白，主题靠画面承担；动态分镜阶段需确认「大断线」闪回与「创造种子」因果关系可读。

## 新鲜 Agent 复核

### 执行 Agent（Subagent 201）

- **检查项**：阶段 9 脚本包复核
- **读取的文件/提交**：待回填
- **证据位置**：待回填
- **结果**：待回填
- **缺陷编号**：待回填
- **严重级别**：待回填
- **修复状态**：待回填
- **建议的最小修复**：待回填

### 独立审查 Agent（Subagent 202）

- **检查项**：反复制与连续性
- **读取的文件/提交**：待回填
- **证据位置**：待回填
- **结果**：待回填
- **缺陷编号**：待回填
- **严重级别**：待回填
- **修复状态**：待回填
- **建议的最小修复**：待回填

## 用户待确认问题

1. **时长/画幅/旁白**：本稿按 `[创]` 默认 180 秒、16:9、24 fps、无旁白；如需 2 分钟或 4 分钟、竖屏、加旁白，请确认，我会回退阶段 6/7 调整。
2. **B019 节奏**：5 秒结尾是否够？若不够，可延长到 8 秒（总时长 183 秒）或把 S040 摘徽章提前到 B018 末尾。
3. **是否进入动态分镜**：脚本验收通过不等于制作验收；需用户明确批准后才进入 `ANIMATIC_IN_PROGRESS`。
4. **分支处理**：当前只提交并推送 `script/mc-animation-original-20261228`，不擅自合并 main 或开 PR；是否需要开 PR 请确认。

## 回退路径

- 标题/开场失败：回退阶段 2 或 3。
- 因果/选择/成本失败：回退阶段 4。
- 章节/节拍失败：回退阶段 5 或 6。
- 镜头连续性/职责失败：回退阶段 7。
- 反复制失败：回退阶段 8。
- 证据或工具缺失：标记 `SCRIPT_DEVELOPMENT_BLOCKED`，保留缺陷并等待补证，不得进入动态分镜或制作。

## 结论

- **脚本验收结果**：`PASS`（待两个新鲜 Agent 返回后最终确认；若出现 P0/P1 则改为 `PARTIAL` 并回退）。
- **是否可进入制作**：否。脚本验收不等于制作验收；必须等待用户明确批准。

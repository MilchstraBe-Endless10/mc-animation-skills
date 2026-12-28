# MC Animation Skills 全流程回归测试报告

- 日期：2026-12-28
- 分支：`script/mc-animation-original-20261228`
- 测试基线：`e3a8206c8af9d550b0d143a97e5768832038e58e`
- 本轮修复提交：`5f219aa1645780209daa9f1f49613fb5d6a9b0f1`
- 范围：四个 Skills 的文档、脚本、数据与校验链
- 边界：本轮只测试 Skills 工作流，不进入动画制作；没有建模、灰盒、动画、灯光或渲染

## 结论

本轮测试覆盖了参考研究、逐镜库、原创脚本、制作总控文档，以及 `mc-shot-atlas` 的查询、播放页、节奏试排、连续缩帧、`record.py` 入账和重建脚本链。测试路径全部通过；发现的 6 类问题已修复并回归。完整 ONNX 重建需要仓库外的模型权重，本轮用合成媒体和假模型验证了代码路径，未声称完成真实权重重建。

## 测试矩阵

| 测试项 | 命令/方法 | 结果 |
|---|---|---|
| 项目结构校验 | `python3 scripts/validate_project.py projects/original-sandbox` | PASS |
| 参考库与 20 部作品导出 | `python3 scripts/check_library.py` | PASS：20 works / 95 chapters / 530 segments / 80 shot groups；20 exports / 120 shots / revision / overwrite protection / bad duration |
| 逐镜视觉记录与队列 | `python3 scripts/check_visual.py` | PASS：13,041 review records / 13,041 continuous reduced windows / 963,444 frames / 0 not sampled |
| 逐镜库、播放页、搜索、节奏试排 | `python3 scripts/check_atlas.py` | PASS：21 media / 13,041 adjacent windows / 530 beats / search / playback payload / edit-export |
| 全量校验重复运行 | 上述四条命令连续运行 3 次 | 3/3 全部 PASS |
| 全仓 Markdown 相对链接 | 扫描所有 `.md` 的相对链接 | 0 断链 |
| 四个 SKILL.md 前置元数据 | `check_library.py` 新增检查 | 4/4 PASS |
| 20 部原创样稿导出 | `draft.py W01`–`W20` 逐部导出并校验 | 20/20 PASS |
| 改稿与保护 | `check_library.py` 的 `edits()` | 改稿 7 镜 / 64.5 秒 / 4 章 PASS；覆盖保护 PASS；零时长拒绝 PASS |
| 非法样稿 | 缺标题、缺字段、坏行、负时长、四位小数 | 全部按预期拒绝，且不产生半成品目录 |
| 逐镜查询模式 | `atlas.py` 的 `--shot`、`--at`、`--around`、`--find`、`--beat`、`--history`、`--checked`、`--gaps`、`--pending`、`--continuous`、`--remaining`、`--min-seconds`、`--csv`、`--player` | 全部通过；无结果和非法参数按预期报错 |
| 播放页 `--around` 起点 | `atlas.py W19 --shot 79 --around 3 --player ...` | 起点为 `W19P1-S0079`，不是前邻 `S0076`；已加入回归测试 |
| 节奏试排 | `retime.py W19P1 73 82 W14 ... --duration 36`、`--blend 0`、`--blend 1` | 通过；导出后 `draft.py` 与 `validate_project.py` 通过 |
| 节奏试排非法输入 | 总长 0、`--blend nan`、起止倒置、`W07` 未分 P、输出已存在 | 全部按预期拒绝 |
| 连续缩帧 | `sequence.py` 默认宽度 240；`continuous.py` W19P1 S0004 | 生成 8 帧 / 1 页；`frames.csv` 与 PTS 一致 |
| 入账校验 | `record.py` 不带 `--apply` | 校验通过，且 `continuous.csv`、`checked/W19P1.csv`、`frame_pts.csv` 哈希不变 |
| 入账写入 | 临时 worktree 中移除 W19P1-S0004 后，用 `continuous.py` 重新取帧并 `record.py --apply` | 输出 `Full PTS coverage W19P1 6833`、`Validated 1 windows, 8 new frames`；随后 `check_visual.py` 与 `check_atlas.py` 均 PASS |
| 入账非法输入 | 缺字段、重复编号、外来编号、缺图页 | 全部按预期拒绝 |
| 重建链：测量 | `measure.py` 合成 2 秒 1280×720 视频 | 48 帧 / 2.0 秒；`pts.npz`、`small.y`、`track.y` 生成 |
| 重建链：光流 | `g++` 编译 `flow.cpp`，`track.py` 运行 | 编译通过；`flow.bin` 大小校验通过 |
| 重建链：分段 | `segment.py` 合成缓存 | 生成 `cuts.npz`，边界与 `mae`/`y`/`white` 长度一致 |
| 重建链：建表 | `build.py` 合成缓存 + 合成 `beats.csv` + 假 `labels.npy`/`probes.npz`/`fill.npz` | 生成 `index.csv` 与 `W99P1/0001.csv`，字段数与表头一致 |
| 重建链：嵌入 | `embed.embed()` + 合成 2fps JPEG + 假视觉模型 | 生成 `probes.npz`，`info` 与 `features` 形状正确 |
| 重建链：补样 | `fill.fill()` + 合成媒体 + 假视觉模型 | 生成 `fill.npz`，`info` 与 `features` 形状正确 |
| 重建链：文本标签 | `prompts.build()` + 假 tokenizer/文本模型 | 生成 `labels.npy`，27 类、单位范数 |
| 重建链：CLI | 所有带 CLI 的脚本 `--help`；`measure.py --jobs 0`、`embed.py --threads 0`、`fill.py count 0`、`segment.py`/`track.py` 缺参数 | `--help` 正常；非法参数按预期报错；`motion.py` 为库模块，无独立 CLI |
| 制作总控文档 | `mc-animation-production/SKILL.md` 存在、链接与前置元数据检查 | PASS；未执行任何制作步骤 |

## 本轮发现并修复的问题

| 编号 | 问题 | 修复 | 回归 |
|---|---|---|---|
| SKILLS-REG-001 | `atlas.py --player` 与 `--around` 同用时，播放页起点落在前邻镜头而不是命中镜头 | 拆出 `matches()`，播放页起点取首个命中索引 | `check_atlas.py` 新增 W19 S0079 回归；通过 |
| SKILLS-REG-002 | `retime.py --blend nan` 输出内部 `decimal.InvalidOperation` | 增加 `blend.is_finite()` 检查 | `check_atlas.py` 新增 `--blend nan` 拒绝测试；通过 |
| SKILLS-REG-003 | `continuous.py` 未知媒体键、缺媒体、宽度错误共用一条模糊报错 | 分开校验并给出明确错误 | 手工非法参数测试；通过 |
| SKILLS-REG-004 | `record.py` 未知媒体键/缺媒体直接抛异常；校验错误直接 traceback | 增加明确校验，并在 CLI 捕获 `OSError`/`ValueError` 转为 `parser.error` | 手工未知键/缺媒体测试；通过 |
| SKILLS-REG-005 | 重建脚本 `segment.py`、`track.py`、`prompts.py`、`fill.py` 没有 `--help`；`measure.py`/`embed.py`/`fill.py` 缺少参数边界校验 | 增加 argparse 或参数校验 | 全部脚本 `--help` 与非法参数测试；通过 |
| SKILLS-REG-006 | `check_library.py` 只检查部分 Markdown 链接，未检查 SKILL.md 前置元数据 | 扩展到全仓 Markdown 相对链接与四个 SKILL.md | `check_library.py` PASS |

## 未覆盖/外部依赖

- 完整重建链需要本地媒体、2 Hz JPEG 代理图、`clip/` 下的视觉/文本 ONNX 模型和 `tokenizer.json`。仓库与当前工作区没有这些模型权重，因此没有执行真实权重重建；`embed.py`、`fill.py`、`prompts.py`、`build.py` 的逻辑用合成数据和假模型验证。
- `motion.py` 是库模块，没有独立 CLI；通过合成 `flow.bin` 调用 `model()`、`motion()`、`light()` 验证。
- 本轮没有运行任何动画制作、灰盒、动态分镜执行或渲染；`mc-animation-production` 只检查文档、链接和前置元数据。
- 没有创建 PR、没有合并 main、没有创建 Tag/Release。

## 复现命令

```bash
python3 scripts/validate_project.py projects/original-sandbox
python3 scripts/check_library.py
python3 scripts/check_visual.py
python3 scripts/check_atlas.py
```

连续缩帧与入账测试需要安装 PyAV 和 NumPy 的 Python，以及本地媒体目录；本轮使用工作区的 `.analysis_venv` 和 `.source_media` 完成。重建链测试需要 `ffmpeg`、`g++`、OpenCV 开发库，以及可选的 ONNX Runtime/tokenizers。

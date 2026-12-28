# MC Animation Skills

## 按镜号研究整部片

[查看逐片复看进度](skills/mc-shot-atlas/references/checked.md) · [查原待核清单](skills/mc-shot-atlas/references/queue.csv) · [按镜头功能改写](skills/mc-shot-atlas/references/transfer.md)

[连续核实最新进度](skills/mc-shot-atlas/references/progress.md) · [W01 开场与叠化](skills/mc-shot-atlas/references/W01-opening.md) · [W14 动作衔接](skills/mc-shot-atlas/references/W14-edit.md) · [W20 倒计时与画幅切换](skills/mc-shot-atlas/references/W20-edit.md)

按镜号查询优先显示连续画面记录。旧摘记和机器候选另行保留。整片进度以各时间轴第一个缺口为准。

[打开 20 部逐镜目录](skills/mc-shot-atlas/references/index.md) · [查看核验范围](skills/mc-shot-atlas/references/method.md) · [用自己的剧本试排](skills/mc-shot-atlas/references/practice.md)

> **历史快照（2026-12-21，仅供追溯）**：下面这段是旧版候选库口径，不代表当前进度。当前参考研究状态为 `REFERENCE_RESEARCH_COMPLETE`：21 个媒体、13,041/13,041 个区间已连续覆盖、963,444 帧；详见 [STATUS.md](STATUS.md) 与 [progress.md](skills/mc-shot-atlas/references/progress.md)。

21 个媒体共约 9 小时 16 分钟。新版沿完整时间轴给出 13,041 个候选区间，关联 530 段剧情节拍和 95 章。旧版当时记录 1,873 个区间带有局部或跨镜观察，其余画面标签以测量和分类为主，当时未完成逐镜连续观看；该口径已被 20/20 连续覆盖取代。既有 80 组关键镜头可继续作专题入门。

> $mc-shot-atlas 找到 W19 约 164 秒的镜头，连看前后，判断哪些可能是一次连续抬手。解释观众为什么紧张，再帮我给原创短片试排节奏。

在仓库根目录运行下列命令，打开生成的 review.html 再选择同名本地 MP4，即可按镜循环、慢放及导出复核笔记。没有原片也能浏览文字表。

```bash
python3 skills/mc-shot-atlas/scripts/atlas.py W19 --at 164 --around 3
python3 skills/mc-shot-atlas/scripts/atlas.py W19 --at 164 --player review.html
python3 scripts/check_atlas.py
```

一套面向新手创作者的 Minecraft 动画研究、原创编剧和制作工作流。它把参考视频拆成可以复用的创作方法，而不是复制任何一部作品的剧情。

## 第一条动画从这里开始

**[20 部参考作品与 20 个原创练习方案 · 按想练的效果选](./skills/mc-animation-storytelling/references/catalog.md)**　每个编号都有选题思路、剧情方案、故事架构、分章节拍、关键镜头和可改写的独立样稿。

第一次建议做 [W19《这份工作只需要点头吗》](./skills/mc-animation-storytelling/assets/W19.md)。一个摊位、两个角色、三次上盘，24 秒能试出喜剧节奏。第三次保留前两次的正面构图，但点头只做一半。先拿方块摆出这个停顿，能看懂再做表情。想知道为什么这样拍，读[参考片的身份误会怎样升级](./skills/mc-animation-storytelling/references/works/W19.md)。

### 直接对 Skill 说

> $mc-animation-storytelling 用 W14 的线索重读方法写一部矿井短片。换掉人物、规则、决定和结尾，给我三章、可拍的动作和两个结局。

> $mc-animation-research 打开我给的视频网址，按场梳理谁做了什么、下一步有什么变化。有争议再回看，不逐帧截图。把方法移交给原创分镜。

> $mc-animation-production 把我改过的短片表排成动态分镜，先检查时间、镜头方向、道具连续性和静音可读性。

### 改稿和导出

在仓库根目录使用 Python 3.9 或更新版本，只需标准库。下面的输出目录为示例，每次选一个新的目录。也可以直接在 Markdown 中创作。

```bash
python3 skills/mc-animation-storytelling/scripts/draft.py W19 ../film-v1
python3 scripts/validate_project.py ../film-v1
# 编辑 film-v1/story-bible.md 后，按新秒数和镜头顺序导出第二版
python3 skills/mc-animation-storytelling/scripts/draft.py ../film-v1/story-bible.md ../film-v2
```

改标题、角色、规则和两种代价时，也要同步改镜头里的动作。脚本只计算时间和编号，保留编剧写下的内容。连续同名章合并，每行一拍一镜。可见动作、行动者、景别与机位、结果、动效或声音提示都能编辑。机位说明合并在 framing，视听提示合并在 effect_recipe，未设计的专业分栏留空。

每次生成故事稿、章节大纲、节拍表、分镜表与项目配置五个文件。视听提示是制作意图。把耗时动作拆成多镜，避免一镜要求两个不连续机位。录音、动画和渲染由后续制作完成。

只装剧情技能时，保留整个 `mc-animation-storytelling` 目录即可读案例和导出。使用三技能之间的交接时，保留 `skills/` 下的同级结构。参见[链接观片流程](skills/mc-animation-research/references/watch.md)和[核验说明](STATUS.md)。

## 解决的问题

- 从视频得到可核对的画面事实、章节、节拍和镜头语言。
- 把“我喜欢这部片的感觉”改写成可执行的创作问题、观众承诺和角色选择。
- 让每个章节、节拍和镜头都能被替换、重排和回归验证。
- 在效果不足时，知道应该改题目、因果、节拍、镜头还是资产，而不是盲目增加特效。

## 制作流程

完整流程、完成标准和当前进度见[制作流程](PROCESS.md)。

## 四个技能

| 技能 | 适用场景 | 入口 |
|---|---|---|
| 逐镜拆解 | 按片、镜号、节拍或秒数检索，核查并迁移镜头节奏 | [逐镜技能](skills/mc-shot-atlas/SKILL.md) |
| 制作总控 | 从参考研究走到可渲染的原创动画 | `skills/mc-animation-production/SKILL.md` |
| 参考研究 | 逐视频建立证据卡、章节、节拍、镜头和节奏数据 | `skills/mc-animation-research/SKILL.md` |
| 剧情与叙事 | 选题、故事架构、章节、拍点、结尾和改稿 | `skills/mc-animation-storytelling/SKILL.md` |

## 空白项目起步

1. 复制 `templates/project.yaml`、`templates/evidence-card.md` 和 `templates/story-bible.md` 到新项目。
2. 先用参考研究技能建立事实卡，给每条判断标注 `[见]`、`[测]`、`[推]` 或 `[创]`。
3. 再用剧情技能抽取功能，不搬运人物、世界观、台词或剧情顺序。
4. 用 `templates/episode-outline.md`、`templates/beat-sheet.csv` 和 `templates/shot-list.csv` 生成原创方案。
5. 运行 `python scripts/validate_project.py <项目目录>` 检查文件、必需字段和列数。证据等级需要对照原始记录复核。

运行 `python3 scripts/check_library.py` 可离线检查所有案例的导航、章节、镜头关联、导出时间线与改稿保护。

## 当前参考库

`reference-cards/` 保存旧研究摘记。新创作优先用上方选片表，那里补齐了长片段落，标明了旧记录的订正。

## 核心原则

1. **先证据，后解释，最后原创。**
2. **参考片只提供功能和约束，原创片必须重新定义人物、地点、代价和结局。**
3. **机器测量不等于人眼观看，ASR 不等于听辨。**
4. **章节必须改变观众知道的内容或角色能做的事。**
5. **镜头先承担叙事职责，再决定景别、机位、运动和特效。**

## 目录约定

- `skills/` 可被 Codex 或其他 Agent Skills 兼容工具加载的技能。
- `skills/*/references/` 技能按需读取的详细规则。
- `templates/` 可以复制并持续编辑的项目模板。
- `reference-cards/` 参考作品的可复用摘要。
- `scripts/` 无第三方依赖的校验脚本。

## 许可证

MIT。参考卡只整理创作方法和本项目已获得的证据摘要，不包含原视频文件。


## 当前执行入口：先脚本，后制作

完整的本地 AI 执行协议位于 [MC 动画项目执行总任务书](docs/MC-ANIMATION-EXECUTION-PROMPT.md)。本任务书是当前执行入口，规定了四个 Skills 的交接、标题问题→开场缺口→因果引擎→章节→节拍→镜头意图→反复制→脚本验收的门禁，以及 Agent 审查、缺陷闭环和 A–F 验收。

当前参考库的 20/20 连续画面与 21 张机器声音卡只代表参考研究层，不代表用户原创项目已经完成。没有脚本门禁和用户明确批准，不得搭建场景、建模、做正式动画或渲染。若本段与旧进度文字冲突，请保留旧历史并按任务书重新核对当前提交、证据和状态。

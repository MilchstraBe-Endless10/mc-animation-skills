# MC Animation Skills

一套面向新手创作者的 Minecraft 动画研究、原创编剧和制作工作流。它把参考视频拆成可以复用的创作方法，而不是复制任何一部作品的剧情。

## 解决的问题

- 从视频得到可核对的画面事实、章节、节拍和镜头语言。
- 把“我喜欢这部片的感觉”改写成可执行的创作问题、观众承诺和角色选择。
- 让每个章节、节拍和镜头都能被替换、重排和回归验证。
- 在效果不足时，知道应该改题目、因果、节拍、镜头还是资产，而不是盲目增加特效。

## 三个技能

| 技能 | 适用场景 | 入口 |
|---|---|---|
| 制作总控 | 从参考研究走到可渲染的原创动画 | `skills/mc-animation-production/SKILL.md` |
| 参考研究 | 逐视频建立证据卡、章节、节拍、镜头和节奏数据 | `skills/mc-animation-research/SKILL.md` |
| 剧情与叙事 | 选题、故事架构、章节、拍点、结尾和改稿 | `skills/mc-animation-storytelling/SKILL.md` |

## 快速开始

1. 复制 `templates/project.yaml`、`templates/evidence-card.md` 和 `templates/story-bible.md` 到新项目。
2. 先用参考研究技能建立事实卡，给每条判断标注 `[见]`、`[测]`、`[推]` 或 `[创]`。
3. 再用剧情技能抽取功能，不搬运人物、世界观、台词或剧情顺序。
4. 用 `templates/episode-outline.md`、`templates/beat-sheet.csv` 和 `templates/shot-list.csv` 生成原创方案。
5. 运行 `python scripts/validate_project.py <项目目录>` 检查字段和证据状态。

## 当前参考库

`reference-cards/` 收录了本项目已经完成章节与节拍整理的 20 部参考作品摘要。它们是研究快照，不是原片脚本，也不替代后续逐帧或人工听辨。

## 核心原则

1. **先证据，后解释，最后原创。**
2. **参考片只提供功能和约束，原创片必须重新定义人物、地点、代价和结局。**
3. **机器测量不等于人眼观看，ASR 不等于听辨。**
4. **章节必须改变观众知道的内容或角色能做的事。**
5. **镜头先承担叙事职责，再决定景别、机位、运动和特效。**

## 目录约定

- `skills/` 可被 Codex 或其他 Agent Skills 兼容工具加载的技能。
- `references/` 技能按需读取的详细规则。
- `templates/` 可以复制并持续编辑的项目模板。
- `reference-cards/` 参考作品的可复用摘要。
- `scripts/` 无第三方依赖的校验脚本。

## 许可证

MIT。参考卡只整理创作方法和本项目已获得的证据摘要，不包含原视频文件。

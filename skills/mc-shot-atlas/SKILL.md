---
name: mc-shot-atlas
description: Query Minecraft animation references by work W01–W20, split part, timestamp, shot number, camera movement, framing, character action, effect, transition, beat or emotion. Use for shot analysis, local replay, comparing editorial choices, and transferring pacing to an original animatic.
---

# MC 动画逐镜拆解

默认用中文。先查[作品与镜号目录](references/index.md)。需要筛选时运行本技能目录下的 `python3 scripts/atlas.py`，只读请求命中的几行以及必要的前后镜。查询、播放页和节奏试排仅依赖 Python 标准库。

## 找到要看的段落

```bash
python3 scripts/atlas.py W07P2 --at 374 --around 2
python3 scripts/atlas.py W19 --shot 79 --around 3
python3 scripts/atlas.py W05 --beat B07 --history
python3 scripts/atlas.py ALL --find 疑推近 --find 紧张 --limit 6
python3 scripts/atlas.py W10 --min-seconds 10 --csv long-windows.csv
python3 scripts/atlas.py W06 --at 77.55 --player W06.html
```

W07 分 P 各自从零开始。时间参数是十进制秒。默认显示前 8 条，`--limit 0` 显示全部，CSV 总是导出全部命中。播放页包含所选媒体全部候选镜，初始定位首个命中。打开生成的文件后选同名本地 MP4。网页播放与浏览器的音画输入能力分开登记。需要研究新链接时先走观片流程，核对版本后再匹配。

## 逐镜判断

1. 对照[字段、证据和复核方法](references/method.md)。先打开原片看完整动作或一个完整场景，再核查边界。素材不可用时保留候选等级。若请求全片，分批沿起止秒顺序推进，保留片头、片尾、黑场及模糊过渡。相邻两窗人物与背景动作连续时考虑合镜，长窗内机位重置时考虑补切。
2. 写镜头编号、分 P、起止、入镜和出镜方式。以人物占幅、视线高度、主体和背景相对位置判断景别与运镜。横向像素移动不能区分摄影机摇动和横移。分别交代背景、人物、道具、光效。
3. 人物动作写成「起势 → 接触或选择 → 结果」，不足三项就注明实际能证实的部分。动作窗只给局部位移线索。单张样图不支持动作顺序、因果、配音或情绪断言。
4. 展开[分段表](references/beats.csv)里的章目标和每个重叠拍。情绪列属于段落阅读。区分谁掌握信息、谁能行动和观众何时察觉。解释这一镜相对前后镜增加了什么，给出一条替代剪法和会损失的效果。创作者动机只能作为假说。
5. 需要原创时抽取时长关系、信息次序或运动规律。换人物、地点、成本、结算动作和画面安排。以用户自己的故事稿为基准。用[案例与练习](references/practice.md)里的方法做静音和删镜测试。
6. 有连续复查证据才将该段升级。保留原始编号，记录合并、拆分、版本、时间、证据来源和未核项目。用放映页导出本次笔记。交付时分别报告时间覆盖、局部画面记录和完整复核数量。

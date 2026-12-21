---
name: mc-shot-atlas
description: Query Minecraft animation references by work W01–W20, split part, timestamp, shot number, camera movement, framing, character action, effect, transition, beat or emotion. Use for shot analysis, local replay, comparing editorial choices, and transferring pacing to an original animatic.
---

# MC 动画逐镜拆解

默认用中文。先查[作品与镜号目录](references/index.md)。需要筛选时运行本技能目录下的 `python3 scripts/atlas.py`，只读请求命中的几行以及必要的前后镜。查询、播放页和节奏试排仅依赖 Python 标准库。

## 先区分证据

先读[本轮覆盖与纠错](references/checked.md)。原始姿态列记录当时的候选判断。按同一编号查本轮记录，优先使用连续画面的修正，再看多点观察，最后才引用原始机器候选。回答注明证据等级，禁止用段落情绪代填单镜动作。调用[按功能改写](references/transfer.md)时选择一个信息变化，改变场景、目标、动作结果，给出一份可试剪的秒表和删镜测试。

```bash
python3 scripts/atlas.py W14 --continuous --shot 97
python3 scripts/atlas.py ALL --checked --find 遮挡 --limit 4
python3 scripts/atlas.py W11 --remaining --limit 3
```

`--checked` 包含多点和连续缩帧，`--continuous` 只看有连续画面记录的候选区间，`--remaining` 只找原动作待核且尚未抽看的行。`--history` 查旧摘记。加 `--around` 会另外显示不符合筛选的相邻行以便比对。筛选只定位播放页起点，页内仍可看全片。

准备新的复看材料时用 PyAV 与 NumPy。MEDIA 指同版本本地原片目录，OUT 和 NEXT 用新目录。生成图页不会自动升级证据。按页逐行查看，缩图有歧义时回原分辨率，记录实看范围、PTS、可见细节、未决问题，再更新对应 CSV 和队列。连续页按 PTS 排序，末页空白格跳过。以播放时间核对前后窗，切勿将相邻候选直接当成独立镜头。

```bash
python3 scripts/sequence.py MEDIA OUT W11P1 --remaining --start 1 --end 40 --width 256
python3 scripts/continuous.py MEDIA NEXT W14P1 95 98 --width 224
```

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

# W11P1《Rainimator 1–3 季及第四季部分》声音卡

**媒体**：`BV1FGLh68EjM_p1.mp4`（6240.20 s）
**证据等级**：`[测]` 音轨/响度/ASR 结果；`[见]` 画面烧录字幕；`[推]` 段落功能；机器边界项不做人工听辨。

## 响度 `[测]`

来源：`.analysis_transcripts/BV1FGLh68EjM_p1_levels.csv`（10 秒窗，625 窗）。

- RMS：最小 -54.19 dBFS，中位 -22.85 dBFS，最大 -11.45 dBFS。
- 峰值：最小 -39.79 dBFS，中位 -9.01 dBFS，最大 3.10 dBFS（有削波）。
- 低于 -38 dBFS 的低响度窗 7 个；全片音轨大部分时间有信号。

## ASR `[测]`

- 模型：faster-whisper `base`，`vad_filter=False`，自动语言检测为英语（置信度 0.911），原始 1234 段。
- 按 `no_speech_prob < 0.6` 且 `avg_logprob > -1.3` 过滤、丢弃纯数字行后余 958 段。
- 文本以英文歌词为主，后段出现英文对白；机器转写有少量同音错字（如「frostbord」「de-underwater's」），只作段落与语义旁证，不当作逐字台词。
- 开头示例：0.0–11.02 s「The flames of the sun is the scourge of the undead, but in this barren snowy region…」；36.36–42.36 s「I remember the day when I got the call…」。
- 片尾示例：6186.84–6192.84 s「She don't want me no more, I'm old news now. Watch me get thrown out like paper towels.」；6204.84–6210.84 s「My dream for what we could have been. That's what I have to move into.」。
- ASR 段表见 `~/.capy/work/sound/W11P1_asr.json`（工作文件，不入库）。

## 分段 `[推]`

| 时间 | 段落 | 依据 |
|---|---|---|
| 0–约 3778 s | 英文歌词段（多首歌曲连播） | ASR 连续歌词；画面烧录英文字幕 |
| 约 3778–4146 s | 歌词减少/过渡段 | ASR 句段稀疏；画面连续记录 |
| 约 4146–6240 s | 英文对白与歌词交替 | ASR 出现成句对白；画面烧录英文字幕 |

## 机器边界（不要求人工听辨）

- 配音与角色的对应关系：机器 ASR 无法确认，按用户要求不做人工听辨。
- 音效（战斗、爆炸、环境声）的来源与逐帧同步：机器未做事件分类，保留为机器边界。
- 音乐节拍与切点的量化对齐：本卡只确认大段落，不宣称切点踩拍。
- 画面烧录英文字幕与 ASR 文本可能有个别出入；逐镜卡只抄画面可辨部分，不以 ASR 回填。

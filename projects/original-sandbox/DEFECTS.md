# 项目缺陷台账 · 《空白任务》

> 本台账记录 `projects/original-sandbox/` 脚本包在阶段 8/9 审查中发现的缺陷。编号 `SCRIPT-001`–`SCRIPT-025`；对应审查编号见每项。所有条目在 2026-12-28 本轮修复并回归。

| 编号 | 级别 | 对应审查编号 | 摘要 | 根因 | 最小修复 | 验证 | 状态 |
|---|---|---|---|---|---|---|---|
| SCRIPT-001 | P1 | REV-ORIG-001 / REV-B02-01 / DEF-REVIEW-015 | 反复制对照输入把练习样例当参考作品；must-not-copy 归属错误 | 未区分 `works/` 与 `assets/` | 重写 `must-not-copy.md`，分列参考作品与练习样例；`anti-copy-review.md` 对照输入分开 | `rg` 核对 works/assets；六项测试重跑 | FIXED |
| SCRIPT-002 | P1 | REV-B02-01 | W20 练习样例「日落」表面元素残留 | 沿用练习样例 `assets/W20` 的日落期限 | 全部改为「任务塔熄灯前」；S021 改为任务塔灯逐层熄灭；删除太阳/黄昏视觉 | `rg "日落|太阳|黄昏"` 仅剩 must-not-copy 禁止项 | FIXED |
| SCRIPT-003 | P1 | REV-ORIG-002 / REV-B02-07 | W01 K1「巨树+低机位小人」视觉签名 | 任务树+低机位比例镜头 | 任务树改任务塔；S006 改城市高位俯瞰；S029/S039 改塔顶固定远景；must-not-copy 列 W01 K1 | `shot-list.csv` S006/S029/S039 检查 | FIXED |
| SCRIPT-004 | P1 | REV-ORIG-003 | W18 两次交付表面元素 | 两次手到手递卡 | 第一次改为老矩把卡放在控制台；第二次改为阿缺把卡放在台阶、小豆自己拿桌上方块；F04 改为「门槛前各自选择」 | `beat-sheet.csv` B005/B015、`shot-list.csv` S009/S032、`screenplay.md` 检查 | FIXED |
| SCRIPT-005 | P1 | REV-B02-02 / DEF-REVIEW-002 | 进度 99%/100% 数值矛盾 | 选择 A 写 99→100，B012 写 99%/+1% | 统一为 100%→99%；选择 A 保持 100%；B012 改「按下完成，城市永远 100%」；opening-gap/causal-engine 同步 | `rg "99%|100%"` 核对 | FIXED |
| SCRIPT-006 | P1 | REV-B02-03 / DEF-REVIEW-006 | S020 单镜内含闪回→现在硬切 | 一镜两个机位 | 硬切移到 S019/S020 之间；S019 停在闪回顶点；S020 只拍现在 | `shot-list.csv` S019/S020、`screenplay.md` 检查 | FIXED |
| SCRIPT-007 | P1 | REV-ORIG-006 / REV-B02-04 | 空白方块来源/数量不连续 | 城边/口袋/树屋/小豆手里至少四块未追踪 | 明确全片两块：城边目标（结尾仍在原地）+ 阿缺口袋方块（S017 放树屋旧印，S032 小豆拿起，S033 歪放）；S026 小豆不再拿方块 | `shot-list.csv` S013/S017/S026/S032/S033/S042、`screenplay.md` 道具链检查 | FIXED |
| SCRIPT-008 | P0 | REV-ORIG-004 / REV-B02-05 / DEF-REVIEW-001 | 阶段 9 提前宣称 COMPLETE/复核通过，复核栏待回填 | 验收文档先写结论后补证据 | 状态改 IN_PROGRESS/PARTIAL；回填 199/200/211 审查结果；P0/P1 修复后重评 | `SCRIPT-ACCEPTANCE.md` 检查 | FIXED |
| SCRIPT-009 | P1 | REV-ORIG-005 | S024 只有一个按钮，S027 出现「旁边的」新建任务 | 控制台道具未交代两个控件 | S024 明确「完成」+「新建任务」两个按钮；screenplay 同步 | `shot-list.csv` S024/S027、`screenplay.md` 检查 | FIXED |
| SCRIPT-010 | P2 | REV-ORIG-007 / REV-B02-06 | B019 5 秒节奏过密 | 5 秒含摘任务扣/UI/走进/拉远 | B019 延长到 8 秒（02:55–03:03），总 183 秒；S040 2s/S041 3s/S042 3s 写入 edit_reason | `beat-sheet.csv` 时间连续到 183s；`validate_project.py` PASS | FIXED |
| SCRIPT-011 | P2 | REV-ORIG-013/014 / REV-B02-08 / DEF-REVIEW-006 | 小连续性：S001 箭头、S004 措辞、S021 倒计时、S028 顺序、S031 位置、S033–S036 空间、任务卡来源 | 分镜字段与剧本未完全同步 | S001 补箭头；S004 统一弹回怀里；S009 先给手腕倒计时 03:00；S028 改输入→警告→确认；S031 老矩从控制室赶到广场；S033–S036 统一树屋门口；S028 控制台吐出任务卡 | `shot-list.csv`/`screenplay.md` 逐镜核对 | FIXED |
| SCRIPT-012 | P2 | REV-ORIG-008/009 / REV-B02-09 / DEF-REVIEW-012/013/014 | 状态/提交/evidence_root/校验范围 | 文档未随修复更新 | 统一 `project.yaml` 与 `SCRIPT-ACCEPTANCE.md`；创建 `evidence/README.md`；写明 validate_project 只查结构；回填最终提交 SHA | `validate_project.py`、`check_library.py` PASS | FIXED |
| SCRIPT-013 | P2 | REV-ORIG-010/011/012 / DEF-REVIEW-011 | F02/F05/F08/F10 用法过度归因 | 功能说明超出画面证据 | F02 改「同类空白方块改义」；F05 改「99% 直接触发灯闪/市民抬头」；F08 改「只出现一次实际接链」；F10 改已有证据 B003/B005/B012 | `reference-functions.md` 与 beat/shot 对照 | FIXED |
| SCRIPT-014 | P2 | REV-B02-10 | 徽章类道具与 W13/W19 相似 | 使用通用「徽章」 | 全片改「任务扣」；must-not-copy 明确不复制满分徽章/全售奖章 | `rg "徽章"` 仅剩 must-not-copy 禁止项 | FIXED |
| SCRIPT-015 | P2 | REV-ORIG-015 / DEF-REVIEW-008/009/010 | 换因测试不充分；知情状态提前；撤销无证据；种子描述不一致 | 文档未按证据收紧 | 换因测试改为「任务电网/总调度师」真实替换；知情状态改为 C01 只发现口袋方块、C02 才发现树屋；删除撤销表述；种子统一「发光种子」 | `anti-copy-review.md`、`episode-outline.md`、`causal-engine.md` 检查 | FIXED |
| SCRIPT-016 | P2 | DEF-REVIEW-007 | 9 个 story_job 是物件/地点标签 | 职责与物件混写 | S006/S016/S017/S018/S019/S020/S024/S025/S026/S029/S030/S031/S032/S033/S034/S035/S036/S037/S039/S040/S041/S042 改为单一故事职责短语 | `shot-list.csv` story_job 检查 | FIXED |
| SCRIPT-017 | P2 | DEF-REVIEW-004/005 | 剧本与分镜台词/镜头头字段不一致；台词计数错误 | 分镜与剧本分别编辑 | S003 补台词；S019 补画外音；S021/S037 补完整台词；S013/S023/S027 补四字段镜头头；主题说明改「三句主题短句」 | `screenplay.md` 与 `shot-list.csv` 逐镜核对 | FIXED |
| SCRIPT-018 | P2 | DEF-REVIEW-015 | must-not-copy 把 W14 误写为答卷/老师/印章 | 参考作品与练习样例混淆 | 按 works/W01–W20 重写；W14 改为箭伤/送人回家/门外持剑者/旧伤质疑/熔炉和食物 | `must-not-copy.md` 检查 | FIXED |

| 编号 | 级别 | 对应审查编号 | 摘要 | 根因 | 最小修复 | 验证 | 状态 |
|---|---|---|---|---|---|---|---|
| SCRIPT-019 | P2 | REV-IND-001 | S020 exit_state 写「老矩开口说这里曾是自由区」，但该句属于 S018，S020 无台词 | 复制了 S018 的台词到 S020 状态 | S020 exit_state 改为「画面回到现在，老矩站在空白区块边缘，风声回来」 | `shot-list.csv` S020、`screenplay.md` S020 检查 | FIXED |
| SCRIPT-020 | P2 | REV-IND-002 | S042/B019/story-bible 说城边方块旁插着空白任务卡，但没有镜头显示卡从树屋台阶移到城边 | 道具位置跨镜未交代 | 删除「旁边插着空白任务卡」，只保留城边方块仍在原地；任务卡留在树屋台阶 | `shot-list.csv` S042、`beat-sheet.csv` B019、`story-bible.md`、`screenplay.md` 检查 | FIXED |
| SCRIPT-021 | P2 | REV-IND-003 | S005 shot-list 未出现任务扣，B003/screenplay S005 有 | 分镜字段漏写 | S005 exit_state 与 effect_recipe 补「阿缺低头看胸前任务扣」 | `shot-list.csv` S005 检查 | FIXED |
| SCRIPT-022 | P2 | REV-IND-004 | S013/S023/S027 camera_position 写「固定」，与 movement 重复 | 机位与运动混写 | 改为「手部」「花旁」「按钮」；screenplay 镜头头同步 | `shot-list.csv`/`screenplay.md` 镜头头检查 | FIXED |
| SCRIPT-023 | P2 | REV-IND-005 | S015/S022/S028/S038 story_job 仍是物件/事件标签 | 职责短语未全部替换 | 改为「把空白拍成有内容的空间」「给选择一个不可逆的发现」「让系统说出代价」「让老矩用规则动作表达接受」；另统一 S003/S005/S007–S010/S012/S013/S023/S027 | `shot-list.csv` story_job 检查 | FIXED |
| SCRIPT-024 | P2 | REV-006 | 验收文档未回填 aafa54f；DEFECTS SCRIPT-016/017 描述与当前字段不完全一致 | 文档滞后 | 回填 aafa54f；更新 SCRIPT-016/017 描述；登记 SCRIPT-019–024 | `SCRIPT-ACCEPTANCE.md`/`DEFECTS.md` 检查 | FIXED |

| SCRIPT-025 | P2 | REV-211-001–008 / REV-200 文档残留 | must-not-copy 仍写城边任务卡；episode-outline「没有按」；opening-gap 种子量词；screenplay 10 处「傍晚」；anti-copy W20 归属；assets 标题缩写；CSV 断言缺每拍有镜/字段非空；P2 状态表述 | 第二轮复核后的文档残留 | 删除 must-not-copy 城边任务卡；改「没有阻止」；改「一颗发光的种子」；10 处「傍晚」改「任务塔熄灯前」；W20 改 assets/W20；补全 assets 标题；补 CSV 断言；更新 P2 状态与 SCRIPT-025 | `rg` 检查、`validate_project.py`、`check_library.py` PASS | FIXED |


| SCRIPT-026 | P2 | REV-INDEP-001 | 发光种子术语在脚本文件间漂移（「创造模式种子」/「创造种子」/「发光种子」混用） | 阶段 2 复核后的术语未全量回填 | 统一使用可见脚本用语「发光种子」，同步 beat-sheet、opening-gap、causal-engine、story-bible、episode-outline、must-not-copy、anti-copy-review | `rg "创造模式种子|创造种子" projects/original-sandbox` 无命中；全文回读 | FIXED |
| SCRIPT-027 | P2 | REV-INDEP-002 | `anti-copy-review.md` 顶部仍只列 `SCRIPT-001`–`SCRIPT-024`，与项目台账已登记到 SCRIPT-025 不一致 | 新一轮文档残留未更新反复制摘要 | 顶部范围更新为 `SCRIPT-001`–`SCRIPT-028`，覆盖本轮登记项 | `rg "SCRIPT-001.*SCRIPT-024" projects/original-sandbox/anti-copy-review.md` 无命中；全文回读 | FIXED |
| SCRIPT-028 | P2 | REV-INDEP-003 | B012 声称任务卡显示「按下完成，城市永远 100%」，但 S024 与剧本未给出该可见证据 | beat-sheet 新增信息未同步到 shot-list/screenplay | 在 S024 的 entry/effect 写入任务卡，并在 screenplay S024 显式写出同一文字 | `rg "按下完成，城市永远 100%" projects/original-sandbox/{beat-sheet.csv,shot-list.csv,screenplay.md}` 三处命中；CSV/编号回归 | FIXED |

## 当前未关闭项

- 无 P0/P1 未关闭。
- 所有 P2 已修复；若后续动态分镜发现新的节奏/可读性问题，按阶段 7 回退并重新登记。

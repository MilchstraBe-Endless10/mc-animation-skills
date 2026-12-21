---
name: mc-animation-storytelling
description: Turn Minecraft animation reference functions into an original premise, story architecture, chapters, beats, shot intentions, and revision tests. Use when the user needs plot design, a story bible, episode outline, or editable shot plan.
metadata:
  short-description: Original Minecraft animation story design
---

# MC Animation Storytelling

已安装同级 [mc-shot-atlas](../mc-shot-atlas/SKILL.md) 时，按编号或秒数查询[逐镜库](../mc-shot-atlas/references/index.md)。需要复用节奏时用 retime.py 对原创稿做一次独立试排，再核对动作时长和代价。自动标签只作检索线索。

用户提到片名、W 编号或希望模仿效果时先读[选片表](references/catalog.md)，仅加载选中的分章卡和对应原创模板。按交付目标选镜组，解释其信息作用。默认用中文，保留用户自己的角色、场景和时长约束。每次改稿同步改动开场证据、选择成本和结尾动作。给出一条替代结局及删除测试。

使用 [draft.py](scripts/draft.py) 时，传入 W 编号或编辑过的样稿路径，再传入一个新目录。按样稿七列格式逐行排镜。导出对应三章起步的短片或自行增减行数。脚本只做机械排时，检查角色称谓、动作因果与道具位置仍需读稿。自由写作不受样稿镜数限制。

The objective is a complete effect with a new story. Reference works supply methods, constraints, and questions. They do not supply the user's characters, world, dialogue, scene order, or ending.

## Six-step writing chain

1. **Title question**. Write three title candidates. For each, state the single question the audience expects answered. Choose the question a character can answer by acting.
2. **Opening gap**. Show a concrete starting fact and withhold one cause, identity, rule, or result. The viewer must be able to ask a specific question.
3. **Causal engine**. Define protagonist desire, obstacle mechanism, two viable choices, and the different cost of each choice.
4. **Chapter relay**. Each chapter records entry goal, event that changes the goal, and exit task that cannot be avoided.
5. **Beat and shot plan**. Each beat changes knowledge, power, relationship, or environment. Each shot has one main job and visible evidence.
6. **Ending settlement**. Pay the title question with an observable action or result. A new question may remain for a sequel, but it cannot erase the promised result.

## Editable record for each scene

Use this order in the outline:

`entry desire | obstacle and who can act it | audience knows / character knows | evidenced action | changed option | irreversible exit result | next actor and task`

## Anti-copy checks

Before approving a scene, run these checks.

- **Name swap**. Replace all names, species, locations, and props. If the scene still mirrors the reference event order, redesign it.
- **Cause swap**. Change the obstacle mechanism while preserving the intended function. If the scene collapses, the method has not been abstracted.
- **Choice test**. Remove the protagonist's choice. If the chapter still reaches the same result, the choice was decorative.
- **Evidence test**. Every “completed”, “must”, or “always” statement points to a visible action, result, or explicit rule.
- **Deletion test**. Remove the scene. If the climax still works unchanged, the scene lacks causal responsibility.

## Beat notation

Use one row per beat in `templates/beat-sheet.csv`:

`beat_id,chapter_id,time_range,actor,action,new_information,power_change,relationship_change,environment_change,visible_evidence,exit_question`

A beat may change one or more dimensions, but at least one change must be non-empty.

## Shot notation

Use one row per shot in `templates/shot-list.csv`:

`shot_id,chapter_id,beat_id,story_job,framing,camera_position,movement,screen_direction,entry_state,exit_state,dialogue_or_text,sound_intent,effect_recipe,edit_reason,evidence_level`

Keep story job separate from execution. A close-up is a framing choice. “Show the character hiding the key” is a story job.

## Revision order

When the draft fails, revise the smallest responsible layer in this order:

1. title question and audience promise
2. protagonist choice and cost
3. chapter relay
4. beat information and power changes
5. shot responsibility and continuity
6. animation, lighting, effects, and render polish

Do not use effects to hide a causal or editorial problem.

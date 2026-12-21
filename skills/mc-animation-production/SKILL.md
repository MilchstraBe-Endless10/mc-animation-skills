---
name: mc-animation-production
description: Plan and execute a Minecraft animation from reference evidence to an editable original animatic, shot list, assets, animation, lighting, render, and review. Use when the user needs an end-to-end workflow or wants to turn reference videos into a repeatable production system.
metadata:
  short-description: End-to-end Minecraft animation workflow
---

# MC Animation Production

已安装同级 [mc-shot-atlas](../mc-shot-atlas/SKILL.md) 时，按编号或秒数查询[逐镜库](../mc-shot-atlas/references/index.md)。做动态分镜前先回看参考镜的前后窗，按本片人物站位和动作重新选择机位。自动标签只作检索线索。

Use this skill as the project coordinator. Keep three layers separate throughout the work.

- **Evidence** records what the reference actually shows or what a tool measured.
- **Interpretation** explains the likely narrative or visual function and must point back to evidence.
- **Creation** defines the user's new story, scene, shot, asset, and effect.

Do not turn a reference plot into the user's plot. Extract reusable functions such as delayed information, a rule demonstration, a choice with a cost, a reveal, a handoff, or a visual escalation.

## Route the work

- For source-video inspection, read [mc-animation-research](../mc-animation-research/SKILL.md) and its evidence reference.
- For title, premise, story, chapters, beats, or shot intention, read [mc-animation-storytelling](../mc-animation-storytelling/SKILL.md).
- For rendering or implementation, use the production stages below and keep the story documents editable.

## Production gates

1. **Premise gate**. The title implies one question that a character must answer through action.
2. **Causal gate**. The protagonist wants something, an obstacle can act, at least two choices are available, and each choice has a different cost.
3. **Chapter gate**. Every chapter starts with a goal and ends with an irreversible change to knowledge, power, relationship, or environment.
4. **Beat gate**. Every beat records who acts, who learns, what option changes, and what evidence the audience receives.
5. **Animatic gate**. A viewer who has not read the script can state who wants what, what blocks them, and why the ending follows.
6. **Scene gate**. Each shot has one primary responsibility: environment, relationship, choice, or clue.
7. **Review gate**. Test a low-resolution render before adding expensive particles, simulations, or final textures.

## Render workflow

1. Lock the story bible and episode outline.
2. Start from the [editable story catalog](../mc-animation-storytelling/references/catalog.md) or the user’s own outline. Time a rough cut with temporary sound. Let the action determine the number of shots.
3. Greybox only the geometry used by the shot list. Check axis, screen direction, and exits.
4. Separate characters, props, environment, lights, and effects so each can be changed independently.
5. Animate key poses first, then transitions. Include anticipation, contact, reaction, and recovery for impacts.
6. Lock camera and edit before final lighting.
7. Render a low-resolution review, record misunderstandings, and revise the smallest responsible layer.
8. Render final passes only after the edit and continuity checks pass.

## Minimum deliverables

- `project.yaml` with source, evidence, story, and production status.
- One evidence card per reference work.
- `story-bible.md` with the original premise and constraints.
- `episode-outline.md`, `beat-sheet.csv`, and `shot-list.csv`.
- An animatic review note that lists what a first-time viewer misunderstood.

## Safety and attribution

Do not include downloaded source videos in this skills repository. Keep source URLs and rights notes in the user's private project. If a reference inspires a design, record the extracted function and the new implementation decision, not a copied scene or line of dialogue.

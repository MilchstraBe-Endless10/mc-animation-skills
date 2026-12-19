---
name: mc-animation-research
description: Analyze Minecraft animation reference videos into evidence-backed cards covering premise, story architecture, chapters, beats, shot language, pacing, effects, and reusable production functions. Use when the task asks to study or compare reference videos.
metadata:
  short-description: Evidence-backed reference analysis
---

# MC Animation Reference Research

Build a reusable reference card for each work. The card must let a creator learn how the work creates an effect without copying its plot.

## Evidence order

1. Capture the work identity, URL, version, duration, resolution, and source file hash.
2. Build a time base from actual packet PTS. Do not calculate time as frame number divided by nominal FPS.
3. Produce navigation sheets and candidate cut windows.
4. Review chapters and shots against the original-size evidence.
5. Record audio measurements or ASR as signals only. Mark anything needing actual listening as pending.
6. Write interpretation only after the factual fields are complete.
7. End with transferable functions and an explicit originality boundary.

## Evidence labels

- `[见]` directly visible in a frame, readable subtitle, or confirmed source text.
- `[测]` reproducible measurement such as PTS, duration, frame difference, RMS, or cut-window result.
- `[推]` narrative or production interpretation based on `[见]` and `[测]`.
- `[创]` a new decision for the user's project.

Never promote a `[推]` or `[测]` into a visible fact. If a frame, subtitle, or audio meaning cannot be verified, write `待核`.

## Reference card fields

For every video, complete the fields in [evidence-card.md](../../templates/evidence-card.md). At minimum include:

- the audience question created by the title or opening
- protagonist, opposing force, rule, and cost
- story architecture and chapter transitions
- beat changes in information, power, relationship, or environment
- shot responsibilities, camera distance, movement, cut or transition function
- effect recipes written as `condition -> action -> viewer-readable result`
- measured pacing and any uncertainty
- transferable functions and a list of elements that must not be copied

## Status vocabulary

Use these states exactly and do not skip a level:

- Viewing: `未播` → `分段已播` → `连续播已证`
- Shots: `候选` → `抽样` → `切点窗已核` → `整片已核`
- Sound: `仅信号` → `ASR假说` → `实际听辨` → `声画同步已核`
- Cross-platform: `未比对` → `抽样配准` → `逐帧登记` → `原尺寸复核`

If evidence is missing, downgrade the state before adding new conclusions.

## What the analysis is for

A good card answers “what should we borrow as a method?” with a function, a condition, and a visible result. It does not answer with a copied sequence of characters and events. Finish with at least three original transfer prompts, for example:

- “How can a rule be demonstrated through an irreversible choice?”
- “How can a chapter end by changing who controls the next action?”
- “Which shot can show the cost before a character explains it?”

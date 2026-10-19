# Stage ladder and PROGRESS.md format

Step 0 writes the ladder; step 5 keeps `PROGRESS.md`, one per topic, beside `MISSION.md` when a teach workspace exists.

## Ladder

Four to six stages, each written as "can X on a fresh case", ordered by the frontier's prerequisite structure and ending at the purpose's fidelity. When the frontier leaves two stages unordered, order them by the genetic order of obstacles: the order in which the field hit them. `judgment`.

Each stage names one gate type:

1. Predict on a fresh case.
2. Derive a detail from the core rule.
3. Diagnose from symptoms using the instruments.
4. Choose between alternatives and justify with magnitudes.
5. Explain the mechanism from memory in five sentences.

An artifact stage's gate is the artifact itself, shipped against the check the ladder names for it.

Each stage names a criterion, such as three of three fresh cases. Gates are generated fresh at test time, so a passed gate measures the person rather than their memory of the log. `finding`: mastery learning (Kulik, Kulik & Bangert-Drowns 1990), with Slavin's 1987 critique that the effects were inflated.

## States

- **locked**: a prerequisite stage is not retained.
- **open**: ready to attempt.
- **passed**: a fresh gate cleared now.
- **retained**: a parallel gate cleared after the spacing gap.
- **decayed**: a retest missed; the stage returns to open.

Only retained counts toward completion. After completion, parallel gates run at one month and three months; a miss decays the stage and reopens the topic.

## Events

The only currency recorded, because each can only happen by doing: fresh gate passed, stage retained, misconception corrected, artifact shipped, return completed, transfer recognized (the pattern noticed inside a different topic, noted in both topics' files).

Rejected mechanics, one line each, so they stay out:

- Streaks punish the lapse pattern the skill is designed for; the return count replaces them.
- Activity points reward the pleasant part.
- Coverage badges: coverage is not learning.
- Leaderboards: no social layer; the honest social version is telling one person your ladder and dates.

`finding`: gamification's cognitive effects are stable; its motivational and behavioral effects are the unstable ones (Sailer & Homner 2020).

## PROGRESS.md template

```md
# Progress: {topic}

Purpose: {build | debug | review | interview}, to {fidelity}. Artifact: {name}, due {date}, {status}.

## Ladder

| # | stage | gate | criterion | state | next retest |
|---|---|---|---|---|---|
| 1 | can predict channel and goroutine semantics on unseen snippets | 1 | 3 of 3 | passed | 2026-10-21 |
| 2 | can diagnose a leak or a race from symptoms with the race detector and a goroutine dump | 3 | 2 of 2 | locked | |

## Return plan

When {cue}, I will {open the topic and run the flagged retests}. Next: {date}, then {date}.

## Events

- {date}: fresh gate passed, stage 1 (P1 to P3).
- {date}: misconception corrected, "channel is a queue" (P1).
```

## MAP.md

At the workspace root: one line per topic with its stage count and state tally, then the prerequisite edges between topics that the frontiers exposed ("Go concurrency needs OS threads at interface level"). Plain Markdown, kept by hand at session end.

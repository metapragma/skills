# learn/LOG.md format

One log per topic, at `learn/LOG.md` in the working directory. Step 2 writes the prediction rows, step 3 fills the response and guilty lemma, step 5 adds the rest. A chat-only session keeps the same shape in the reply.

## Template

```md
# Log: {topic}

Opened: {date}. First failed prediction: {date, same session, or pending}. Returns: {count}.

## Predictions

| id | claim | because | confidence | target | result | response | guilty lemma | retest |
|---|---|---|---|---|---|---|---|---|
| P1 | the send completes immediately | a channel is a queue | 4 | rendezvous semantics (stage 1) | fail, found after 1 | lemma-incorporation | channel is a queue | yes |

## Surprises

- {date}: {one line}

## Artifact

{name}, due {date}, {status}. Or: declined, because {the person's reason}.

## Parked

Parked {date}. Why: {reason}. Next concrete step: {step}.
```

## Rules

- The two header metrics are the only ones: time from opening the topic to the first failed prediction, and the return count. They stand in for streaks and points.
- `result` is one of pass, fail, not run. `response` is one of the four in [`METHOD.md`](METHOD.md), or none on a pass. `guilty lemma` is the because that failed, in the person's words.
- A pass whose because the run refuted stays a pass, with the refutation noted in its result cell.
- On a fail, the result cell records the hold-back outcome: "found after 1", "found after 2", or "explained after 2".
- A right answer flipped under a challenge becomes a fail, noted "flipped under challenge", with the retest flag.
- `retest` is yes on every miss at confidence 4 or 5. Those rows are the first thing a returning session runs.
- `target` names the mechanism or silent failure mode the prediction probes and the stage it serves.
- The artifact line is written once, decline included; a declined artifact is the main predictor of a missed return, so the reason earns the line.
- The parked line is written when the person stops the topic.

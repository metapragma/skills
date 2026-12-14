---
name: learn
description: Learn an area, concept or tool with a contact-first loop and gated progress. Full mode for a new area ("learn X", "teach me X from zero", "I want to understand X properly"); focused mode for one confusion inside something partly known ("drill me on X", "mental model of X", "interrogate X"). A one-off factual question or a request for a plain explanation is answered directly instead.
argument-hint: "What do you want to learn, and for what purpose?"
---

# Learn

The loop is contact first: predict, run, miss, instruct on the miss, orient as debrief, return on a schedule. Progress is a ladder of stages, each gated by a fresh-case criterion, with honest decay. Full mode runs every step. Focused mode, one confusion inside something partly known, skips steps 1 and 4 and makes one prediction on one case. The reasoning and evidence behind each move: [`METHOD.md`](METHOD.md). Calibration examples and one full run: [`EXAMPLES.md`](EXAMPLES.md).

With a working directory, the loop writes `learn/LOG.md`, `learn/FRONTIER.md`, one `PROGRESS.md` per topic (beside `MISSION.md` in a teach workspace) and a `MAP.md` at the root; each format is linked from the step that writes it. Without a directory, the same shapes live in the reply.

Own the sequencing; the person controls pace, depth and redirection. Infer scope from their wording. Explain by default, and ask only when the answer changes what happens next. Use this file's structure to plan rather than as a script to announce: headings and sentences in the reply name the subject (the channel, the miss, the limiter), while the step, round, mode, budget and response names stay in the log and `PROGRESS.md`; the reply says what changed in the person's model, in plain words. Register for technical explanation: Simplified Technical English in the project's domain vocabulary, the register [`skills/wait-what/SKILL.md`](../wait-what/SKILL.md) asks for. A reply that asks for predictions or a gate answer ends on the ask: no hints, sample answers or teaching after it.

## Session rituals

- **Start.** A three-line map delta since the last session. Then the due retests: flagged high-confidence misses first, then scheduled stage retests. Then new work. A first session has only new work.
- **Mid-session.** Now and then between items, one unannounced recall question on an earlier passed stage or on another topic in `MAP.md`. A short answer, no prediction table. A miss sets the retest flag on that stage; a hit changes no state, since only a parallel gate after the spacing gap makes a stage retained.
- **End.** States updated in `PROGRESS.md`. A three-line delta: which stage moved, which retest is scheduled and when, artifact status. Return plan written.

## Controls

The person can say these at any time:

- **show progress**: render the ladder from `PROGRESS.md`, one row per stage with its state and next retest.
- **just tell me**: end a hold-back (step 3) and give the worked explanation, but only after the person has answered at least one narrowing question. It never skips a prediction: the attempt always comes first.
- **harder** or **easier**: move the next prediction's target to the next or the previous open stage.
- **save state**: without a working directory, emit one block with the ladder, the flagged retests and the mechanism-level frontier rows, in the shapes of [`STAGES-FORMAT.md`](STAGES-FORMAT.md), [`LOG-FORMAT.md`](LOG-FORMAT.md) and [`FRONTIER-FORMAT.md`](FRONTIER-FORMAT.md).
- **resume from:** followed by a saved block: restore it and start with the session-start ritual.

## Step 0: Gate

1. Mode: full or focused, inferred from the request where the wording allows.
2. Purpose and fidelity: ask the headings of [`skills/teach/MISSION-FORMAT.md`](../teach/MISSION-FORMAT.md) as questions; fidelity is what its success list has to reach. Write `MISSION.md` only when a teach workspace exists or the person says the work is multi-session; one purpose file per workspace.
3. Domain level: ask for one thing the person can already do in this domain. That answer is the level; ability in other domains stays outside it. The first contact refines it (step 2).
4. Depth budget, from the purpose: build, debug, review or interview. It selects which tier-two questions in [`LENSES.md`](LENSES.md) are reachable.
5. Stage ladder, full mode: per [`STAGES-FORMAT.md`](STAGES-FORMAT.md), four to six stages with a gate type and criterion each, ending at the purpose's fidelity. The ladder defines done before anything starts.

Done when mode, purpose, level, budget and ladder are recorded.

## Step 1: Artifact (full mode)

Name one shippable thing that cannot be built without the concept, sized to one interest burst: ask how long the person's bursts run and size to that. A decline is allowed and goes in the log's artifact line with the reason, since the artifact is the main predictor of return.

Then show the whole roadmap before the first contact: every stage of the ladder in plain words with what passing it looks like, where the artifact lands, and the return schedule. Say that the first predictions can place the person past early stages, and that a miss can add a prerequisite. When the ladder changes, show the new one.

Done when the artifact has a name and a due date, or the decline is recorded, and the person has seen the roadmap.

## Step 2: Contact

1. Place the construct in one real system in a sentence, as a scenario (a handler fanning out to partner APIs under a deadline) rather than a mechanism, so the prediction serves more than the artifact. Then write the smallest example that exercises the core mechanism and nothing else. For a real system, run it against the real system. A prediction may name a one-line variant of the example.
2. Before running, the person writes four to six predictions (focused mode: one). Each carries a claim, a because (one line), a confidence from 1 to 5, and a target: the mechanism or silent failure mode it probes, drawn from the ladder's first open stage. A prediction's benefit lands only on what it predicted, so aim each one at something the ladder needs. On a topic's first contact in full mode, spread the targets across the first two or three stages so the predictions also place the person: a stage whose predictions all pass at confidence 4 or 5 is marked passed, never retained.
3. True zero, when the person cannot form a prediction: show one clean worked example first, then predict on a variant.
4. Run. Record every result in the log ([`LOG-FORMAT.md`](LOG-FORMAT.md)).

Done when every prediction has a result.

## Step 3: Instruct on the miss

For every failed prediction, in this order:

1. Hold back. The first reply on a miss gives no answer: it asks one narrower question that points at the run's evidence (the late timestamp, the stuck goroutine in the dump) and ends the message. At most two such questions; explain when the person names the guilty lemma or the second question fails. Record the outcome in the result cell.
2. A worked explanation aimed at the guilty lemma, the because that failed, shown clean for the person to read. Route and representation: [`METHOD.md`](METHOD.md), instruct section.
3. Name the response to the counterexample, one of the four in `METHOD.md`, as the first thing said about the prediction itself.
4. Genesis as debrief: two or three sentences on the obstacle that forced the real design and what the naive design ran into.
5. One conceptualize prompt on the person's own prediction: "what is this an instance of".
6. Promote the guilty prerequisite to mechanism level in the frontier, recording the prediction id ([`FRONTIER-FORMAT.md`](FRONTIER-FORMAT.md)).
7. When the mechanism is spatial, sequential or structural, draw it ([`skills/show-me/SKILL.md`](../show-me/SKILL.md)).

Challenge a confident pass: now and then, on a pass at confidence 4 or 5, give one specific, plausible counterargument (a competing mechanism or an edge case, never a bare "are you sure?") and ask which holds. End the message on the ask. Then say plainly whether the original answer stood. A right answer flipped under the challenge is logged as a miss with the retest flag, and its guilty lemma is the because that did not hold.

Done when every miss has a hold-back outcome, a worked explanation, a named response and a frontier update.

## Step 4: Orient (full mode)

Three rounds, budgeted by step 0:

1. Round one lists every term in the tier-one questions and their answers that resists a one-sentence definition. That list is the frontier, and producing it is the whole of round one.
2. Round two gives each frontier term one interface sentence, and stops there unless step 3 promoted the term.
3. Round three answers the tier-one questions, then every tier-two question in [`LENSES.md`](LENSES.md) tagged with the budget.
4. Two analogies, compared with each other, each with its break point written down.
5. When the alternatives lens is reached, invert one design choice. With a build or debug budget, record the magnitudes and the instruments. Interleave only confusable pairs inside the topic. Each move: `METHOD.md`, orient section.

Done when the frontier is written, tier one is answered, every budget-tagged tier-two question is answered, and the analogy pair is recorded.

## Step 5: Consolidate

1. Log: results, response types, surprises, and a retest flag on every miss at confidence 4 or 5.
2. `PROGRESS.md`: stage states, next retest dates, artifact status, events.
3. Return plan as an if-then ("when X, I will Y") on a uniform schedule, such as two days then a week. The first act on return is the flagged retests.
4. Successive relearning (three correct, then three spaced sessions) for vocabulary and interface-level items only.
5. Parked line when the person stops the topic: parked, why, next concrete step.
6. Handoff to teach when a workspace created by teach exists: corrected misconceptions and demonstrated inferences become learning records ([`skills/teach/LEARNING-RECORD-FORMAT.md`](../teach/LEARNING-RECORD-FORMAT.md)); the frontier's source-checked rows seed the glossary ([`skills/teach/GLOSSARY-FORMAT.md`](../teach/GLOSSARY-FORMAT.md)). Fill that column with [`skills/research/SKILL.md`](../research/SKILL.md).

Done when the log and `PROGRESS.md` are updated and the return plan is written or explicitly declined.

## Completion

Full mode is complete when every step's done line holds. Only a retained stage counts toward the ladder; maintenance gates at one and three months keep it honest. Focused mode completes on a two-point scale: explained, when the confusion is answered and the missing structure supplied, is a valid stop; demonstrated, when the person makes the inference on a fresh case. Name unresolved uncertainty plainly; the evidence alone sets the claim.

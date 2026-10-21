# Lenses

The questions step 4 of [`SKILL.md`](SKILL.md) answers. Tier one runs every time. Each tier-two question carries, in brackets, the depth budgets that reach it: build, debug, review, interview, or all. Answer every tier-two question whose bracket holds the current budget.

The epistemic questions (smallest example, counterexample, prediction, surprise) live elsewhere: they became steps 2, 3 and 5.

## Tier one

- **Invent.** What would I have to invent if this did not exist, and what is my naive first attempt? Where does the naive attempt fail?
- **Break.** Where does it fail silently, as opposed to loudly?
- **Predict.** What do I predict for the smallest example before I run it?

## Tier two

### Scenarios

- In which systems does this carry business load, what does it do in each, and what breaks there without it? [all] List the common uses: five or six is the usual count, fewer when the thing genuinely has fewer, more when it is genuinely used in more (a request handler fanning out to partner APIs under a deadline; a worker pool draining a job queue; a pipeline stage feeding the next; a nightly batch computing ledger balances in parallel).
- Which of those scenarios wants this construct as is, and which is really a job for its nearest alternative? [all; answered once the miss is instructed]

The scenarios lens applies to the topic and to every frontier term at mechanism level; interface-level terms keep their one sentence.

### Design space

Constraints:

- What physical, economic or human limit makes this a problem rather than a chore? [all]
- What is the core mechanism, the one move that does the work? [all]
- Which parts are the hard core nobody changes, and which are the protective belt every implementation tweaks? [build, review] The answer feeds the frontier: belt items stay at interface level, per [`FRONTIER-FORMAT.md`](FRONTIER-FORMAT.md).

Alternatives (reaching this lens triggers the inversion move in [`METHOD.md`](METHOD.md)):

- What did this give up to get what it gets? [build, review, interview]
- What did the losing alternatives give up? [review, interview]
- Did it win on merit, or on path dependence and incentives? [review, interview]
- What came before it, and why did that fail? [interview]

Boundaries:

- Which failure modes are loud and which are silent? [build, debug]
- What does it assume without saying? [build, debug]
- What is it most often confused with, and what exactly is the difference? [all]
- What is one layer below it and one layer above? [build, debug]
- What did the designers refuse to add, and why? [review]
- What is the famous production failure? [debug; source-check it before use, per `FRONTIER-FORMAT.md`]

The layer-above-and-below question and the confused-with question are the systematic probe for unknown unknowns: they surface the terms the person did not know to ask about.

### Numbers

- What are the three or four magnitudes that make every trade-off legible? [build, debug]

### Instruments

- How do experts see inside it when it breaks? [build, debug]
- Which failure modes does the tooling reveal the designers expected? [build, debug]
- What does it refuse to let you see? [build, debug]

### People

- Who holds design authority, and what is their stated philosophy? [review]
- What is the strongest critique by someone competent? [review, interview]
- Where do experts disagree with each other? [review]
- Where does the field keep its ground truth, as opposed to folklore? [all]

### Time

- What is changing right now? What would make it obsolete? [review]

### Learner

- To what fidelity, for what purpose? [all; asked at step 0]
- What am I mapping this onto, and where does the mapping break? [all; answered as the analogy pair]

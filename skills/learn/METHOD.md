# Method

The moves behind the steps in [`SKILL.md`](SKILL.md), each with why it is there. A move tagged `finding` rests on the evidence table at the end; a move tagged `judgment` is a design call with no direct evidence, kept because it makes the loop run.

## Contact

- **The because line.** A prediction without a reason only tells you that you were wrong. A prediction with a reason points at the guilty lemma: the belief that failed. Every prediction carries one. `finding`: self-explanation (Bisra et al. 2018); elaborated retrieval (Pan & Rickard 2018).
- **Confidence, 1 to 5.** High-confidence misses are corrected more durably and also resurface more a week later, so they carry the retest flag and come first on return. `finding`: hypercorrection (Butterfield & Metcalfe 2001; Butler et al. 2011; Metcalfe 2017).
- **Targeting.** The benefit of a prediction lands only on the item predicted. Aim each one at a mechanism or silent failure mode from the first open stage, so every miss buys something the ladder needs. `finding`: prequestion specificity (Pan & Carpenter 2023; 2025 multilevel meta-analysis).
- **Attempt, then instruct.** A short attempt without scaffolding, then instruction on the miss. Scaffolding the attempt adds nothing; the instruction afterwards is where the gain is, so it is part of the step. `finding`: productive failure (Sinha & Kapur 2021).
- **Smallest example against the real thing.** For a tool or a codebase, the example runs against the actual system, and verified behavior is kept apart from illustrative values. `judgment`.

## Instruct

- **Explanation route.** Six layers, each adding a relationship, distinction or consequence rather than harder vocabulary: bare instance (the smallest concrete case in plain words), intuition (what the instance means in general), concrete model (one instance worked through), mechanism (the steps that make the result follow), precision (the terms, assumptions and exceptions needed to use the idea correctly), expert depth (trade-offs, competing models and boundary cases for the person's purpose). Enter at the layer where the prediction broke and climb only as far as the miss needs. What the simpler layer got right stays, and each refinement is stated as one. `judgment`, carried over from drill.
- **Pair the idea with the instance.** Introduce the concept and work a specific instance in the same response, instance first when that reads better. Name who does what to which thing, and spend words on the causal step that joins two claims. Within one explanation, stay on the case it opened with; switching stories mid-explanation costs the reader. Across the topic, the artifact motivates and gates but does not bound what a concept is explained through: the scenarios lens in [`LENSES.md`](LENSES.md) carries each concept out into the systems it lives in. `judgment`.
- **Representation.** Mechanisms: parts, states, causal links, and what changes when a condition changes, with association kept apart from intervention. Formal concepts: definitions, relationships, derivations and counterexamples; an implication need not be a cause. Decisions: evidence, assumptions, values and alternatives, each separated. Spatial or sequential structure: a diagram or trace, following [`skills/show-me/SKILL.md`](../show-me/SKILL.md). An instance uses particular people, objects and values; when state changes, follow the same case through the change, one ordinary path before the variant. `judgment`, carried over from drill.
- **Worked example, shown clean.** The explanation is a complete worked example that the person reads. Asking them to explain it back spends the working memory the example needs. `finding`: worked examples (Barbieri et al. 2023).
- **Conceptualize prompt.** One question on the person's own prediction: "what is this an instance of". Conceptualize prompts outperform "justify your answer" by about two to one. `finding`: self-explanation prompt type (Bisra et al. 2018).
- **Refutation loop.** Conjecture (the prediction with its because), test (the run), counterexample (the miss), revise. A counterexample gets one of four responses, and naming it is the first thing said about the prediction, once the mechanism has been explained:
  - *Monster-barring*: dismiss the case as not real. Keeps the model and hides the error.
  - *Exception-barring*: shrink the claim's domain to exclude the case. Changes the model.
  - *Monster-adjustment*: reinterpret the case so it fits. Keeps the model and hides the error.
  - *Lemma-incorporation*: name the hidden assumption and add it as a condition. Changes the model.

  The first and third are the tempting ones; naming makes the choice visible. `judgment`, with support from case comparison (Alfieri, Nokes-Malach & Schunn 2013).
- **Genesis as debrief.** After the instruction, two or three sentences: the problem situation, the naive attempt, the obstacle it hit, the move it forced. It follows the worked example because history after instruction beats history as an opener. `finding` (van Gulik-Gulikers 2005; Glaubitz 2010).
- **Hold back, briefly.** On a miss, up to two narrower questions that point at the run's evidence come before the explanation. This is chosen against the finding: scaffolding the attempt adds nothing (Sinha & Kapur 2021), so the cost is time, not learning. It is kept because it stops the person from skipping the attempt. Two questions cap the cost, and the worked explanation always follows, since that is where the gain is. `judgment`.
- **Challenge a confident pass.** A specific counterargument against a right answer at confidence 4 or 5 tests whether its because holds, not only its claim. The risk is training the person to change a right answer under pressure, so the counter must be a real competing mechanism, the verdict comes plainly after, and a flip is logged as a miss. `judgment`, with indirect support from self-explanation (Bisra et al. 2018); no direct evidence is known for this move.

## Orient

- **Three rounds.** Round one lists every term in the tier-one questions and their answers that resists a one-sentence definition; that list is the frontier, and the round ends with the list and nothing answered. Round two gives each term one interface sentence. Round three answers tier one, then every tier-two question in [`LENSES.md`](LENSES.md) tagged with the budget. `judgment`.
- **Interface before mechanism.** A term stays at one sentence until a failed prediction names it; rules in [`FRONTIER-FORMAT.md`](FRONTIER-FORMAT.md). Introduce a term through the running case at first use and keep one name for it. The person using a term is weak evidence that they hold it. `judgment`, with elaborative interrogation weaker at low prior knowledge (Dunlosky et al. 2013).
- **Analogy pairs.** Two analogies, compared with each other, each with its break point written down. Map the roles and relationships, say how the mapping explains the real case, then say where it stops. Prefer a familiar situation that needs no second unfamiliar subject; a coherent analogy is a bridge, and the evidence lives in the subject itself. `finding`: analogical encoding (Alfieri, Nokes-Malach & Schunn 2013).
- **Inversion.** Flip one design choice, derive what breaks, and read the rationale off the breakage. Run it once the alternatives lens is reached. `judgment`.
- **Interleave confusables only.** Mix practice only across pairs inside the topic that get confused with each other; everything else stays blocked. `finding`: interleaving moderators (Brunmair & Richter 2019).

## Return

- **Quick recall mid-session.** Unannounced recall of an earlier stage or another topic is retrieval practice, which beats restudy. It is not interleaving, since unrelated items give no discrimination to learn, and a gap of minutes is not spacing, so a hit never makes a stage retained. `finding`: testing effect (Rowland 2014; Yang et al. 2021).
- **Uniform spacing.** Retests on a fixed gap, such as two days then a week; expanding schedules add nothing. `finding` (Latimier, Peyre & Ramus 2021; Cepeda et al. 2006).
- **Flagged misses first.** The first act on return is the retests flagged at confidence 4 or 5, since those are the errors that come back. `finding`: hypercorrection decay (Butler et al. 2011).
- **Successive relearning, narrowly.** Three correct recalls, then three spaced sessions, for vocabulary and interface sentences only. `finding`, small evidence base (Rawson & Dunlosky 2011 and later).
- **If-then return plan.** "When X, I will Y", written once the purpose is confirmed, since the plan needs a goal behind it. `finding`: implementation intentions (Gollwitzer & Sheeran 2006; 2024 update).
- **Positive feedback, no rewards.** Name what the person did; the events in `PROGRESS.md` are the record, and the rejected mechanics in [`STAGES-FORMAT.md`](STAGES-FORMAT.md) stay out. `finding` (Deci, Koestner & Ryan 1999).

## Evidence

Numbers were verified against the sources during the design session on 2026-10-19; cite by author and year.

| Move | Finding | Source |
|---|---|---|
| Predict then test | Classroom testing effect g 0.50 across 222 studies; feedback improves it; lab effect doubles with feedback (0.73 vs 0.39) | Yang et al. 2021; Rowland 2014 |
| Spaced return | Spaced retrieval vs massed g 0.74; expanding vs uniform g 0.03 | Latimier, Peyre & Ramus 2021 |
| Optimal gap grows with retention interval | | Cepeda et al. 2006 |
| Because line | Self-explanation g 0.55 (64 studies); conceptualize prompts 0.87 vs justify 0.42 | Bisra et al. 2018 |
| Because line, transfer | Transfer of retrieval d 0.40; elaborated retrieval adds 0.23 | Pan & Rickard 2018 |
| Targeting | Prequestion effect specific g 0.54, general g 0.04; replicated 0.66 vs 0.01; depends on studying answers afterwards | Pan & Carpenter 2023; 2025 multilevel meta-analysis |
| Attempt then instruct | Productive failure g 0.36 (53 studies); 0.37 to 0.58 at high fidelity; scaffolding the attempt adds nothing (g minus 0.08) | Sinha & Kapur 2021 |
| Worked example clean | Worked examples g 0.43; prior-knowledge moderation inconsistent; explaining the example can hinder | Barbieri et al. 2023 |
| Compare cases | Case comparison d 0.50 (57 experiments) | Alfieri, Nokes-Malach & Schunn 2013 |
| Confidence, retest first | Hypercorrection replicated; high-confidence errors corrected more and also recur more at one week; stronger with domain familiarity | Butterfield & Metcalfe 2001; Butler et al. 2011; Metcalfe 2017 |
| Interleave confusables | g 0.42 overall; stronger with between-category similarity; blocking better for word lists (g minus 0.39) | Brunmair & Richter 2019 |
| Elaborative interrogation tiering | Moderate utility; weaker with low prior knowledge | Dunlosky et al. 2013 |
| Genesis as debrief | History-as-introduction unconfirmed (several hundred pupils); history after conventional instruction significantly better on immediate and delayed tests (260 pupils) | van Gulik-Gulikers 2005; Glaubitz 2010 |
| Artifact | Project-based learning d 0.71 (46 effects, 30 articles); quasi-experimental, heterogeneous | Chen & Yang 2019 |
| Stage gates | Mastery learning d 0.52 (108 evaluations); criterion 80 to 90 percent; later critique that effects were inflated | Kulik, Kulik & Bangert-Drowns 1990; Slavin 1987 |
| Rejected mechanics | Gamification cognitive g 0.49 stable; motivational 0.36 and behavioral 0.25 unstable; narrative frame and social interaction moderate behavioral | Sailer & Homner 2020 |
| Positive feedback, no rewards | Expected tangible rewards undermine intrinsic motivation; positive feedback enhances it | Deci, Koestner & Ryan 1999 |
| If-then plan | d 0.65 (94 tests); 0.27 to 0.66 across 642 tests; needs a strong goal intention | Gollwitzer & Sheeran 2006; 2024 update |
| Successive relearning | Three spaced recalls beat three massed; criterion three then three sessions; small evidence base, declarative materials | Rawson & Dunlosky 2011 and later |

Judgment only, kept and tagged: the hold-back (chosen against the productive failure finding), the challenge on a confident pass, the six lenses and their tiering, the depth budget, the forced naming of the response, the stage states, the genetic tiebreaker, the artifact sized to a burst, the two header metrics.

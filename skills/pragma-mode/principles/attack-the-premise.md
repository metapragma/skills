# Attack the Premise

When two or more fixes that share one premise have failed the same gate, suspect the premise, not the fixes.

**Why:** Each failure under a shared premise is evidence about the premise.

**Pattern:**
- **Write the premise down.** The premise is the one sentence that every failed fix assumed.
- **Test it before the next fix.** Find an observation that would come out differently if the premise were false, and make it. Look at how the failures are distributed, not only at how large they are. Write the test as a rerunnable script per [Build the Lever](build-the-lever.md).
- **Read what the premise did not predict.** If the evidence contradicts the premise, look for what the failures share. If one part lands on the losing side on every run, something puts it there. Find what puts it there. That is the next "why" per [Fix Root Causes](fix-root-causes.md).
- **Remove the asymmetry instead of compensating for it**, per the [Laziness Protocol](laziness-protocol.md). Change what puts the part on the losing side. A mechanism that cleans up after it, such as a return path, a shared pool, or a periodic rebalance, leaves the cause in place and adds work on every run.

**Stop:**
- Do not start the next fix before the premise is written down and tested.
- If the evidence supports the premise, the premise is not the cause. Look for the cause elsewhere and keep the test as evidence.

This principle is distinct from [Redesign from First Principles](redesign-from-first-principles.md), which rebuilds a design around a new requirement. It questions a fact the current design assumes.

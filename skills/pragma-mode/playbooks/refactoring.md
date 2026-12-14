### Refactoring

**You own the contract. The structure changes; the behavior does not.** A
cleanup that reveals a missing feature or a real bug splits it out: the
structural change ships first against the pinned behavior, and the rest goes
to Feature or Bug fix. Large, cross-cutting restructuring uses
[No playbook fits](../SKILL.md#no-playbook-fits).

1. Learn the contract with [how](../../how/SKILL.md), then pin the behavior
   before any structure moves, following [Pin the behavior](#pin-the-behavior)
   below. Type checks and lint are not a pin.
2. Name the structure the code is missing, per
   [model-the-domain](../principles/model-the-domain.md). Boring code stays
   when its shape is already clear and local. The reshape must delete branches
   or invalid states, not add indirection.
3. Name the target shape: the modules, types, and call graph you'd build today
   (see [redesign-from-first-principles](../principles/redesign-from-first-principles.md)).
   When the target spans more than one function, sketch it with
   [codebase-design](../../codebase-design/SKETCH-FIRST.md) first.
4. Subtract before you add: delete dead code, collapse one-caller wrappers,
   and drop redundant validators and orphaned references before introducing the
   new shape (see [subtract-before-you-add](../principles/subtract-before-you-add.md)).
5. Move in small steps, each keeping the pin green. For an internal API
   reshape, migrate every caller and delete the old API in the same pass, per
   [migrate-callers-then-delete-legacy-apis](../principles/migrate-callers-then-delete-legacy-apis.md).
   Check each rename against the actual files; renames silently miss usages in
   strings, docs, and configuration. Mechanical edits can go to a delegate with
   an exact brief.
6. Prove the behavior is unchanged with [verification](../../verification/SKILL.md),
   replaying the step 1 pin against the final code.
7. Keep the change only if it lowers reader load somewhere, per
   [minimize-reader-load](../principles/minimize-reader-load.md). Otherwise
   revert it.
8. Run [code-review](../../code-review/SKILL.md). With the user's go-ahead, run
   [Committing](committing.md): the subtraction first, then the reshape.

#### Pin the behavior

Identify the affected public behavior before moving structure: outputs, errors,
compatibility, and relevant side effects or ordering. State the structural
improvement being sought.

Run relevant existing checks on the pre-change candidate and preserve the results
with its revision and relevant dirty-content identity. For meaningful coverage
gaps, capture representative behavior with a characterization test, snapshot,
or old-versus-new comparison using the project's tools. Agree new test boundaries
as [tdd](../../tdd/SKILL.md) requires. Choose cases that could expose the change,
not a mandatory harness for every rename. If a baseline cannot run, explain the
gap before claiming equivalence.

A characterization records existing behavior, which may include bugs. Compare
it with the intended contract and keep discrepancies visible. Freeze relevant
inputs and control nondeterminism so differences mean something; document any
normalization that could hide a meaningful change.

Preserve meaningful assertions; do not update expected results just because the
new code differs. For wider changes, replay the baseline against the final
candidate or compare old and new behavior under equivalent conditions. Account
for changed callers and discovery paths without assuming compatibility
obligations vanished. Report exercised cases, observed differences, and untested
paths; matching samples are evidence, not proof of every possible behavior.

**Reply:** the structure that changed, the pin you held it against, the
equivalence evidence, the reader-load change, and what shipped versus what you
reverted. No new behavior.

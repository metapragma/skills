---
name: preflight
description: Review behavioral parity before a rewrite, code version migration, architectural refactor, or ownership transfer that replaces existing behavior or its implementation. Skip mechanical edits that preserve behavior by construction.
---

# Preflight

Use this review when replacing all or part of an implementation, even if its public
interface stays the same. Skip mechanical edits such as a symbol rename with no
external references. Use the project's existing plan, tests, and review process.

## Parity review

Before implementation, identify the original revision and inspect the affected
code, callers, and tests. Trace observable results, permissions, failure paths,
side effects, and downstream consumers. For example, trace a notification from
the triggering action to its recipients. A routing entry alone cannot prove delivery.

Record each behavior with its source, intended outcome, and regression check.
Classify it as preserve, intentionally change, intentionally remove, or unresolved.
The original code establishes the baseline. Approved requirements determine the
target. Cite the decision for each change or removal. Silence in a new design
does not authorize deletion. Resolve material differences before implementation.
Ask the user only for decisions that the available evidence cannot settle.

Derive regression cases from the inventory. Reuse existing tests and retain useful
assertions before removing old code. For preserved behavior, compare equivalent
inputs and outcomes. For approved differences, test the new expectation.

Give the reviewer the original revision, replacement, and approved decisions.
Have the reviewer independently trace the original behavior and compare it with
the replacement. Reconcile omissions in the inventory and report any gaps in
verification before claiming parity.

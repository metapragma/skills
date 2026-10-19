# learn/FRONTIER.md format

The lazily expanded prerequisite list for a topic, at `learn/FRONTIER.md`. Round one of orient seeds it; failed predictions promote items.

## Template

```md
# Frontier: {topic}

| term | level | interface sentence | promoted by | source checked |
|---|---|---|---|---|
| blocking and wakeup | mechanism | A goroutine parks on a channel operation until a counterpart arrives, and the scheduler wakes it. | P1 | yes |
| epoll | interface | The kernel facility the netpoller uses to wait on many sockets at once. | | no |
```

## Rules

1. The default level is interface: one sentence, then stop.
2. Promotion to mechanism happens only when a failed prediction names the term as its guilty lemma. Record the prediction id.
3. Expansion depth is one level. A second level opens only after a second prediction fails on the expanded item.
4. Items the lenses classify as protective belt default to interface and resist promotion; hard-core items are the only mechanism candidates.
5. **Source-checked gate.** A row enters a glossary or a reference document only once its source-checked column reads yes. Fill the column with [`skills/research/SKILL.md`](../research/SKILL.md) against primary sources.

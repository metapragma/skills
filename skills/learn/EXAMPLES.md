# Examples

Four calibration examples for the instruct voice, then one full run of the loop.

## Lead with a map, not a menu

User: "Help me understand this toy job system end-to-end. Submitting creates a queued job. A worker claims it and marks it running. Only that worker can report success or failure. Success finishes the job; failure puts it back in the queue. A client can cancel only queued jobs."

Example response:

> A job moves between waiting and being worked on. Its state tells us which actions are allowed; the worker that claims it is the one allowed to report the result.
>
> Let's follow one illustrative job, J, with two workers, A and B:
>
> 1. The client submits J. It enters `queued`, so the client can still cancel it.
> 2. Worker A claims J. It becomes `running`. The client can no longer cancel it, and only A can report what happened to this attempt.
> 3. A reports failure. J goes back to `queued`. It is the same job waiting for another attempt, not a new job. Because it is queued again, the client can cancel it now.
> 4. Before the client cancels, worker B claims J. It becomes `running` again. This time B, not A, is allowed to report its result.
> 5. B reports success. J is finished.
>
> Notice that failure in step 3 did not finish the job: it made another attempt possible. And cancellation became available again because the state changed back to `queued`. Next we'll look at what happens when a cancellation and a worker's claim arrive close together.

This response introduces the names through one case, explains why cancellation becomes possible again, and keeps the broader route moving. For a real project, verify its rules rather than importing this example's behavior or inventing a reason for a design decision.

## Illustrate a distinction without inventing a flow

User: "How is a necessary condition different from a sufficient one?"

> A necessary condition must hold for something to be true. A sufficient condition guarantees it, though it may not be the only way.
>
> For an integer to be divisible by 6, it must be divisible by 3. So divisibility by 3 is necessary, but not sufficient: 9 is divisible by 3 and not by 6. Divisibility by 12, on the other hand, guarantees divisibility by 6, so it is sufficient. It is not necessary: 18 is divisible by 6 without being divisible by 12.

The numbers make each claim checkable. This concept needs examples and relationships, not a sequence of events.

## Revise a model, not just its wording

User: "When is a cached answer unsafe to reuse? I assume it's valid until it expires."

Example response:

> Suppose we save a price for ten minutes. Two minutes later, the shop changes that price. Our saved copy still has eight minutes left on its timer, but it is already out of date.
>
> The timer tells us when to stop reusing the copy. It doesn't check whether the original has changed in the meantime. An unexpired copy can therefore be stale: it no longer matches the source.
>
> Whether that matters depends on what we promised. If a page may show an approximate price updated every ten minutes, this copy might be acceptable. If checkout must use the current price, the timer alone cannot establish that this copy is safe to use.

If the user wants to test their understanding, offer a different case: "A report requests yesterday's closing figures, and the cache contains exactly those figures. Does today's source update make that answer invalid? Why?" Let them answer before discussing it. Otherwise stop; supplying the explanation is not evidence that they independently applied it.

## Change representation and respect uncertainty

User: "Does correlation imply causation? Just explain; don't quiz me."

Start with named events the user can picture, then show how one might cause the other or how a third event might affect both. If a diagram helps, explain what each arrow means. The observed association alone need not distinguish these accounts; choosing among them requires more evidence and assumptions. The example illustrates the alternatives rather than establishing which is true. Answer and close without a comprehension check.

If a user already distinguishes these accounts, work on their actual uncertainty rather than restarting the basics. If they lack the meaning of an arrow, explain it directly instead of asking them to infer it.

## A full run: two goroutines and a channel

The bold step labels below are annotations for reading this file. The reply to the person carries none of them: it is headed by the subject and reads as prose, with the step bookkeeping in the files.

**Step 0.** Request: "learn Go concurrency; I'm building a token-bucket rate limiter for a service." Full mode. Purpose build, fidelity "ship the limiter under load and explain why it holds". The person can already write a Go HTTP handler and has read about goroutines. Budget: build. Ladder, five stages:

1. Can predict channel and goroutine semantics on unseen snippets. Gate 1, three of three.
2. Can diagnose a goroutine leak or a data race from symptoms using the race detector and a goroutine dump. Gate 3, two of two.
3. Can choose channel, mutex or atomic for a given case and justify it with magnitudes. Gate 4, two of two.
4. Ships the limiter under load. Artifact.
5. Can explain the trade-offs against one alternative runtime model from memory. Gate 5, five sentences.

**Step 1.** Artifact: the token-bucket limiter, due in three days. The person's interest bursts run about two evenings, so the first cut is the bucket and one handler. The reply then shows the five stages in plain words, the limiter as stage 4, and the two-days-then-a-week retest schedule, before the first snippet.

**Step 2.** Smallest example: one unbuffered channel, one goroutine that sends, main that receives after a one-second sleep, with a timestamp printed on each side. The reply shows the example and asks for predictions, and ends there. Predictions, written before running:

| id | claim | because | confidence | target |
|---|---|---|---|---|
| P1 | the send completes immediately | a channel is a queue | 4 | rendezvous semantics (stage 1) |
| P2 | main receives the value after its sleep | the value waited in the channel | 3 | buffering (stage 1) |
| P3 | the program exits cleanly | main returning ends every goroutine | 2 | goroutine lifetime and leaks (stage 2) |
| P4 | with a buffer of one, the send returns before the receive | buffer space lets the sender continue | 3 | buffering (stage 1), on a one-line variant |

Run, then the buffered variant. P1 fails: the send's timestamp lands a second late, after the receive. P2 passes with a because that P1 just refuted, and the result cell says so. P3 and P4 pass. As placement, stage 1 had a miss and stage 2's one pass was at confidence 2, so neither starts as passed.

**Step 3, on P1.** Hold-back first: the reply asks only "the send's timestamp is a second late; what was the sender waiting for?" and ends there. The person answers "for main to wake up and receive", which names the rendezvous, so the result cell reads "found after 1". Worked explanation, shown clean: the rendezvous first (sender and receiver each park until the other arrives, then the value crosses), then the same program with a buffer of one (the send returns at once, the receive still waits), then the nil-channel case (both sides park forever). Response, named before anything else about the miss: lemma-incorporation. The guilty lemma "a channel is a queue" becomes "a send completes when a receiver takes the value or buffer space exists; a channel is a rendezvous that may carry a buffer". Genesis, as debrief: servers holding tens of thousands of idle connections made one OS thread per connection too costly in memory and switch time; the forced move was cheap user-space threads multiplexed by a runtime scheduler, with blocking-looking I/O parked on a netpoller. Conceptualize prompt, "what is your P1 an instance of", leads the person to "assuming a decoupling the design left out on purpose". Frontier: "blocking and wakeup" promoted to mechanism, promoted by P1; "epoll", "OS thread cost" and "GC" stay at interface. The rendezvous is sequential, so it gets a two-lane trace.

**Step 4.** Round one lists goroutine, channel, scheduler, netpoller, rendezvous, buffer, blocking, wakeup, data race, GC. Round two gives each one sentence. Round three answers tier one and the build-tagged tier two: the constraint is connection count against thread cost; the core mechanism is parking and waking a goroutine on a channel operation; the silent failure is a goroutine that blocks forever and leaks; the magnitudes are a goroutine stack (a few kilobytes), an OS thread stack (megabytes), and a switch (hundreds of nanoseconds in user space, microseconds through the OS); the instruments are the race detector and a goroutine dump on SIGQUIT. Analogy pair: a channel as a handshake at a door, which breaks once a buffer exists because the door then has a shelf, against a channel as a post box, which breaks on the unbuffered case because nothing is ever left behind. Inversion: if sends never blocked, backpressure would vanish and the limiter would need its own queue bound, which is the choice the rendezvous makes for you.

**Step 5.** Log updated; P1 carries the retest flag. Stage 1 moves from open to passed after three fresh snippets. `PROGRESS.md` schedules the stage-1 retest two days out, then a week. Return plan: "when I open the limiter branch, I will first rerun P1 on a fresh snippet." Session-end delta: stage 1 passed; P1 retest due in two days; artifact in progress, due in three days.

# Engineering notes

[Back to Poohkao Platforms](../README.md) · [Architecture and roadmap](https://poohkao-platforms.vercel.app/engineering)

Design decisions, trade-offs, and open work behind the projects on my profile.

## SET-PULSE flagship: market data ingestion and replay

```text
UDP / journal file → Decoder → Sequencer → Bounded ring → Consumers
                               │                          │
                     gaps · duplicates · reorders    Journal → Replay
```

This is a design, not a release. I will build it independently of the [Practice repository](https://github.com/Poohkao2026-beep/set-pulse-practice) and will not reuse its code. Exchange adapters, recovery policies, allocation checks, and byte-for-byte replay verification are still to do. [Roadmap](https://poohkao-platforms.vercel.app/engineering#setpulse) · [Design note](https://poohkao-platforms.vercel.app/blog/set-pulse)

- **Determinism needs a definition.** Pin the engine version, configuration, initial state, and captured inputs. A shared interface alone does not make concurrent execution deterministic.
- **Bound memory and pressure.** No allocation after start-up on the hot path, defined queue-full behavior, and visible overflow.
- **Detection is not recovery.** A gap event says state is incomplete. Restoring it depends on the feed protocol, so it belongs in a documented adapter.
- **Persistence is explicit.** Journal framing, versioning, checksums, and torn writes need defined behavior. Accepting an event into memory is not the same as writing it durably.

**Next:** event-model spec → malformed-input and sequence fixtures → allocation and overflow checks → replay comparisons → reproducible latency and throughput numbers.

## PeakPulse Core: understand the primitive first

A bounded, array-based MPMC queue with per-slot sequence numbers, plus a separate SPSC queue. Full and empty results leave retry, drop, or backoff to the caller.

**The MPMC queue is not strictly lock-free.** A producer paused between claiming and publishing a slot can delay consumers, and the repository has a test that shows it. CI builds on Windows and Linux and runs ASan/UBSan and TSan on Linux. The checked-in benchmark is a short, unpinned run on one machine, not a performance claim.

[Implementation and limitations](https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore#queue-design) · [Benchmark methodology](https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore/blob/main/docs/benchmarking.md)

## Chropexlash: replay has a capture boundary

How do you explain an agent failure from the observations that caused it: tool responses, file changes, clock reads, and other runtime effects? The planned stack is C++17 capture, Rust trace and replay workers, and Python integration. None of it has shipped.

Replaying a recorded model response and asking for a new one are different operations. A useful debugger has to say which effects it did not capture before it claims determinism. The [interactive concept](https://poohkao-platforms.vercel.app/chropexlash) shows that workflow with hand-written browser fixtures.

## Daybreak: calm software with clear boundaries

Choose the next study task, protect focus time, and review progress in English or Thai. The hosted preview uses Next.js and React, IndexedDB for guest records, and optional Firebase accounts and sync. AI study support and weather go through server-side routes.

- **Local first:** guest records stay in the browser, with JSON backup and restore. First load and cloud features need a connection.
- **AI is optional:** study support needs sign-in and consent; planning never depends on it.
- **Source scope:** the public repository holds the launcher and the earlier Foundation edition. Running its source starts Foundation; the launcher opens the hosted preview.

The [preview guide](https://github.com/Poohkao2026-beep/Daybreak-study-planner/blob/main/packages/planner-launcher/README.md) lists the stack, release checks, and what still needs validation, mainly account sync and provider readiness.

## Technical focus

- **Systems:** C and C++20, object lifetime, memory ordering, bounded queues, cache behavior, contention.
- **Data integrity:** sequencing, explicit anomaly events, journal formats, durability, reproducible replay.
- **Product engineering:** JavaScript, React, Next.js, IndexedDB, offline and recovery states, provider failures.
- **Fundamentals:** Python, SQL, data structures, and [algorithm practice](https://leetcode.com/u/OSKMOUNTAIN2027/).

## How I work

- **Correct, then fast.** Write down invariants and failure cases before measuring. Publish workload, hardware, compiler flags, and limits with any number.
- **Make failure visible.** Gaps, rejected hand-offs, persistence errors, and provider outages should each be distinguishable and counted.
- **Test the contract, not the happy path.** Wraparound, contention, malformed input, interrupted recovery, replay divergence.
- **Name the debt.** Each deferred item gets what is deferred, why, what can break, and what triggers the fix. Right now that means Daybreak's account-sync validation and SET-PULSE's unbuilt replay and allocation checks.
- **Trust boundaries are design work.** Check identity on the server, keep credentials server-side, treat every input as untrusted, and treat local-first and replayable as features, not security guarantees.

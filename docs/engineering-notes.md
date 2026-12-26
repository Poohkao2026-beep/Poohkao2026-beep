# Engineering notes

[Back to Poohkao Platforms](../README.md) · [Architecture and roadmap](https://poohkao-platforms.vercel.app/engineering)

These notes explain the design decisions, trade-offs, and open validation work behind the projects on my profile.

## Architecture · Make the contract inspectable

### SET-PULSE flagship: a separate design for market data ingestion and replay

```text
UDP / journal file → Decoder → Sequencer → Bounded ring → Consumers
                               │                          │
                     gaps · duplicates · reorders    Journal → Replay
```

This is a design, not a release. I plan to implement the flagship independently, without a dependency on the Practice repository or reuse of its code. Exchange adapters, recovery policies, allocation checks, and byte-for-byte replay verification still need to be implemented and validated. [Flagship roadmap](https://poohkao-platforms.vercel.app/engineering#setpulse) · [Design note](https://poohkao-platforms.vercel.app/blog/set-pulse)

- **Define determinism precisely.** Pin the engine version, configuration, initial state, and captured external inputs. A shared interface alone does not make concurrent execution deterministic.
- **Bound memory and pressure.** Target no dynamic allocation after initialization on the defined hot path. Specify queue-full behavior and expose overflow; bounded storage needs an explicit recovery policy.
- **Separate detection from recovery.** A gap event identifies incomplete state. Restoring that state depends on the feed protocol and belongs in a documented adapter contract.
- **Make persistence explicit.** Journal framing, versioning, integrity checks, and incomplete writes need defined behavior. Accepting an event into memory is different from persisting it durably.

**Next evidence:** event-model specification → malformed-input and sequence fixtures → allocation and overflow checks → replay comparisons → reproducible latency and throughput measurements.

### PeakPulse Core: understand the primitive before composing the system

The public implementation uses a bounded, array-based MPMC queue with per-slot sequence numbers. Full and empty results leave retry, drop, or backoff decisions to the caller. Its tests and benchmark harness provide concrete code to inspect alongside the design.

The repository documents a critical limitation: **the queue is not strictly lock-free**; a producer paused between claiming and publishing a slot can delay consumers. CI runs ThreadSanitizer, ASan and UBSan on x86-64 and ARM64 Linux, mutation checks, and an MSVC build on Windows; the macOS arm64 jobs have not had a GitHub runner since 15 December 2026. GenMC shows, at small bounds, that each acquire and release in the SPSC queue is needed; the MPMC queue has no such proof yet. The published numbers come from one shared cloud VM, and the first latency table understated the tail because it timed items from when they were sent; the harness now times from when each item was due.

[Read the implementation and limitations](https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore#queue-design) · [Benchmark methodology](https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore/blob/main/docs/benchmarking.md)

### Chropexlash: replay has a capture boundary

The concept asks how to explain an agent failure using the observations that influenced it: tool responses, relevant file changes, clock observations, and supported runtime effects. The proposed stack explores C++17 capture, Rust trace/replay workers, and Python integration; these are planned components, not shipped capabilities.

Replaying a recorded model response and requesting a new generation are different operations. A useful debugger must declare unsupported effects and incomplete traces before claiming determinism. The [interactive concept](https://poohkao-platforms.vercel.app/chropexlash) demonstrates that workflow with authored browser fixtures.

## Technical focus

- **Systems:** C/C++20, object lifetime, memory ordering, bounded queues, cache behavior, and contention. Distinguish atomic operations from progress guarantees.
- **Data integrity:** sequencing, explicit anomaly events, journal formats, durability boundaries, and reproducible replay.
- **Fundamentals:** Python, SQL, data structures, and [algorithm practice](https://leetcode.com/u/OSKMOUNTAIN2027/). Understand the mechanism and failure modes before adding another abstraction.

## Engineering principles

| Principle | How I approach the work |
| :--- | :--- |
| **Correctness before speed** | Define invariants and failure conditions, then measure. Publish workload, hardware, compiler settings, and limitations with performance results. |
| **Architecture as explicit decisions** | Write down responsibilities, ownership, contracts, and rejected alternatives. Keep assumptions close to the code that relies on them. |
| **Visible failure** | Distinguish network gaps, rejected handoffs, and persistence failures. Counters should explain what happened. |
| **Tests that challenge the contract** | Exercise wraparound, contention, malformed input, interrupted recovery, and replay divergence. Treat planned checks separately from completed verification. |
| **Understand before abstracting** | Trace data movement, allocation, scheduling, and external effects. Choose a tool for its constraints as well as its features. |

## Technical debt · Keep the cost visible

My standard for debt is a decision record: **what is deferred, why, who owns it, what can fail, and what triggers repayment**.

- **Prioritize by consequence:** data loss, broken access boundaries, and correctness defects come before cosmetic cleanup. Record likelihood, impact, and the cost of waiting.
- **Refactor in reviewable steps:** establish the behavior to preserve, change one boundary at a time, and keep a rollback path. Add a regression check when it protects a meaningful failure case.
- **Close with evidence:** a migration needs a recovery check; a concurrency change needs relevant stress and sanitizer evidence; an optimization needs a comparable baseline. A green build answers only part of the question.

Current examples are visible in the work: PeakPulse’s missing MPMC model check and dedicated-hardware latency gate, and SET-PULSE’s missing `fsync` durability and fuzz targets. Naming them makes the next investment clearer.

## Security and trust boundaries

Security is a design and verification responsibility. These are the questions I bring to a system, with implementation status documented per project:

| Boundary | Questions that guide the design |
| :--- | :--- |
| **Untrusted input → internal state** | Are lengths, formats, sequence ranges, and resource budgets checked before parsing or applying changes? What happens to truncated or malformed input? |
| **Agent execution → trace storage** | What may be captured? How would secrets be excluded or redacted, access scoped, tenants isolated, and retention enforced? These remain Chropexlash design requirements. |
| **Dependency → release** | What changed, which permissions are required, and what verifies the shipped artifact? Can an unsafe release be rolled back and affected data recovered? |

Replayability still needs capture consent and careful handling of private data, and it is not a security certification.

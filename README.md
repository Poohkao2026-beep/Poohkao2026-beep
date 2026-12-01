<div align="center">
  <img src="assets/poohkao-logo.svg" alt="poohkao.platforms logo" width="360">

  <h1>Poohkao Platforms</h1>
  <p>I’m Poohkao. I build C++ systems that make failures easier to explain and software that makes studying feel less overwhelming.</p>
  <p><strong><a href="https://poohkao-platforms.vercel.app/">Explore Poohkao Platforms</a></strong></p>
  <p><a href="https://github.com/Poohkao2026-beep/set-pulse-practice#run">Run a replay</a> · <a href="https://daybreak-study-planner.vercel.app/planner">Try Daybreak</a> · <a href="https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore#build-and-test">Build the C++ queue</a></p>

  <a href="https://mail.google.com/mail/?view=cm&fs=1&to=poohkao2026@gmail.com">
    <img src="https://img.shields.io/badge/Gmail-3D6B58?style=flat-square&logo=gmail&logoColor=white" alt="Gmail">
  </a>
  <a href="https://leetcode.com/u/OSKMOUNTAIN2027/">
    <img src="https://img.shields.io/badge/LeetCode-3D6B58?style=flat-square&logo=leetcode&logoColor=white" alt="LeetCode">
  </a>
</div>

## Selected work

**[SET-PULSE Practice](https://github.com/Poohkao2026-beep/set-pulse-practice)** · Public C++20 learning exercise  
Generate a synthetic event stream, write it to a journal, and compare two replay digests. The [foundation notes](https://github.com/Poohkao2026-beep/set-pulse-practice/blob/main/docs/foundation-notes.md) explain what I learned, what the tests cover, and what they don’t. Practice is standalone: it is not an early flagship build or a dependency, and none of its code will be reused in the flagship.

**[Daybreak](https://daybreak-study-planner.vercel.app/planner)** · Public web preview in English and Thai  
Choose your next study task, set aside focus time, and see what’s coming due. Guest records stay in the browser. [Launcher + Foundation](https://github.com/Poohkao2026-beep/Daybreak-study-planner) contains the launcher and an earlier edition, not the source of the hosted Planner.

**[PeakPulse Core](https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore)** · Public early-stage C++20 library  
Pass messages between threads without letting the queue grow. See the [verified Windows and Linux builds](https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore/pull/5) and [benchmark methodology](https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore/blob/main/docs/benchmarking.md). The library is not a finished telemetry or simulation engine.

[Architecture & roadmap](https://poohkao-platforms.vercel.app/engineering) · [Engineering principles](#engineering-principles) · [Security](#security-and-trust-boundaries)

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

The repository documents a critical limitation: **the queue is not strictly lock-free**; a producer paused between claiming and publishing a slot can delay consumers. The current CI builds cover Windows and Linux, but do not establish sanitizer coverage or cross-platform performance. The checked-in benchmark sample is a preliminary, unpinned run on one machine.

[Read the implementation and limitations](https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore#queue-design) · [Benchmark methodology](https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore/blob/main/docs/benchmarking.md)

### Chropexlash: replay has a capture boundary

The concept asks how to explain an agent failure using the observations that influenced it: tool responses, relevant file changes, clock observations, and supported runtime effects. The proposed stack explores C++17 capture, Rust trace/replay workers, and Python integration; these are planned components, not shipped capabilities.

Replaying a recorded model response and requesting a new generation are different operations. A useful debugger must declare unsupported effects and incomplete traces before claiming determinism. The [interactive concept](https://poohkao-platforms.vercel.app/chropexlash) demonstrates that workflow with authored browser fixtures.

<br>

<div align="center">
<img src="assets/daybreak.svg" alt="daybreak. A little more structure. A little less pressure." width="100%">
</div>
<div align="center">
  <a href="https://poohkao-platforms.vercel.app/daybreak">Daybreak product website</a> · <a href="https://poohkao-platforms.vercel.app/daybreak/th" lang="th">ภาษาไทย</a>
</div>

<br>

<div align="center">

**[Watch the daybreak. film](https://youtu.be/jAtZK2XFjIM)**

**[Try the planner](https://daybreak-study-planner.vercel.app/planner)** · [Launcher + Foundation](https://github.com/Poohkao2026-beep/Daybreak-study-planner) · [Preview guide](https://github.com/Poohkao2026-beep/Daybreak-study-planner/blob/main/packages/planner-launcher/README.md)

</div>

## Daybreak · Calm software, practical boundaries

Choose the next study task, protect focus time, and review progress in English or Thai. The hosted preview uses Next.js and React, IndexedDB for guest records, and optional Firebase-backed accounts and synchronization. Study support and weather cross separate server-side provider boundaries.

- **Local ownership:** guest planning records stay in the browser; JSON backup and restore provide a recovery path. First use and cloud features need connectivity.
- **Optional services:** AI study support requires sign-in and consent. Ordinary planning does not depend on AI responses.
- **Clear source scope:** the public repository contains the preview launcher and an earlier Foundation edition. Running its root source starts Foundation; the launcher opens the current hosted preview.

The [preview guide](https://github.com/Poohkao2026-beep/Daybreak-study-planner/blob/main/packages/planner-launcher/README.md) records the stack, release checks, access requirements, and remaining validation. Account synchronization and provider readiness need their own evidence beyond a successful build.

## Technical focus

<p>
<img src="https://img.shields.io/badge/JavaScript-1F1D1A?style=flat-square&logo=javascript&logoColor=EAE5DC" alt="JavaScript">
<img src="https://img.shields.io/badge/React-1F1D1A?style=flat-square&logo=react&logoColor=EAE5DC" alt="React">
<img src="https://img.shields.io/badge/Next.js-1F1D1A?style=flat-square&logo=nextdotjs&logoColor=EAE5DC" alt="Next.js">
<img src="https://img.shields.io/badge/IndexedDB-1F1D1A?style=flat-square&logoColor=EAE5DC" alt="IndexedDB">
<img src="https://img.shields.io/badge/C-1F1D1A?style=flat-square&logo=c&logoColor=EAE5DC" alt="C">
<img src="https://img.shields.io/badge/C++20-1F1D1A?style=flat-square&logo=cplusplus&logoColor=EAE5DC" alt="C++20">
<img src="https://img.shields.io/badge/Python-1F1D1A?style=flat-square&logo=python&logoColor=EAE5DC" alt="Python">
<img src="https://img.shields.io/badge/SQL-1F1D1A?style=flat-square&logoColor=EAE5DC" alt="SQL">
</p>

- **Systems:** C/C++20, object lifetime, memory ordering, bounded queues, cache behavior, and contention. Distinguish atomic operations from progress guarantees.
- **Data integrity:** sequencing, explicit anomaly events, journal formats, durability boundaries, and reproducible replay.
- **Product engineering:** JavaScript, React, Next.js, IndexedDB, and account-aware data flows; make offline, recovery, and provider-failure states understandable.
- **Fundamentals:** Python, SQL, data structures, and [algorithm practice](https://leetcode.com/u/OSKMOUNTAIN2027/). Understand the mechanism and failure modes before adding another abstraction.

## Engineering principles

| Principle | How I approach the work |
| :--- | :--- |
| **Correctness before speed** | Define invariants and failure conditions, then measure. Publish workload, hardware, compiler settings, and limitations with performance results. |
| **Architecture as explicit decisions** | Write down responsibilities, ownership, contracts, and rejected alternatives. Keep assumptions close to the code that relies on them. |
| **Visible failure** | Distinguish network gaps, rejected handoffs, persistence failures, and provider outages. Counters should explain what happened. |
| **Tests that challenge the contract** | Exercise wraparound, contention, malformed input, interrupted recovery, and replay divergence. Treat planned checks separately from completed verification. |
| **Understand before abstracting** | Trace data movement, allocation, scheduling, and external effects. Choose a tool for its constraints as well as its features. |
| **Usability is system behavior** | Make consent, offline limits, recovery, language, and accessibility part of the product contract. |

## Technical debt · Keep the cost visible

My standard for debt is a decision record: **what is deferred, why, who owns it, what can fail, and what triggers repayment**.

- **Prioritize by consequence:** data loss, broken access boundaries, and correctness defects come before cosmetic cleanup. Record likelihood, impact, and the cost of waiting.
- **Refactor in reviewable steps:** establish the behavior to preserve, change one boundary at a time, and keep a rollback path. Add a regression check when it protects a meaningful failure case.
- **Close with evidence:** a migration needs a recovery check; a concurrency change needs relevant stress and sanitizer evidence; an optimization needs a comparable baseline. A green build answers only part of the question.

Current examples are visible in the work: PeakPulse’s sanitizer and platform gaps, SET-PULSE’s unverified replay and allocation targets, and Daybreak’s remaining account-sync and recovery validation. Naming them makes the next investment clearer.

## Security and trust boundaries

Security is a design and verification responsibility. These are the questions I bring to a system, with implementation status documented per project:

| Boundary | Questions that guide the design |
| :--- | :--- |
| **Untrusted input → internal state** | Are lengths, formats, sequence ranges, and resource budgets checked before parsing or applying changes? What happens to truncated or malformed input? |
| **Browser → account data** | Is identity verified on the server? Is access authorized for the specific record and account? What survives sign-out or an account switch? |
| **App → external provider** | Are credentials kept server-side, shared context intentional, and consent explicit? Can the core workflow tolerate timeout, quota exhaustion, or provider failure? |
| **Agent execution → trace storage** | What may be captured? How would secrets be excluded or redacted, access scoped, tenants isolated, and retention enforced? These remain Chropexlash design requirements. |
| **Dependency → release** | What changed, which permissions are required, and what verifies the shipped artifact? Can an unsafe release be rolled back and affected data recovered? |

A local-first design still needs access controls wherever cloud services exist. Replayability still needs capture consent and careful handling of private data. Neither property is a security certification.

## Connect

For systems engineering, market data tooling, local-first products, agent debugging, or technical documentation: **[poohkao2026@gmail.com](mailto:poohkao2026@gmail.com)**.

[Platform](https://poohkao-platforms.vercel.app/) · [Engineering journal](https://poohkao-platforms.vercel.app/blog/set-pulse) · [Help center](https://poohkao-platforms.vercel.app/help) · [LeetCode](https://leetcode.com/u/OSKMOUNTAIN2027/)

Away from the terminal, I practice guitar. Steady progress, one chord—or one well-understood problem—at a time.

<br>

## GitHub activity

<div align="center">
  <table border="0">
    <tr>
      <td align="center" width="50%">
        <img src="https://github-stats-extended.vercel.app/api?username=Poohkao2026-beep&theme=tokyonight&hide_border=true&show_icons=true" alt="GitHub Stats" width="100%" />
      </td>
      <td align="center" width="50%">
<img src="https://github-stats-extended.vercel.app/api/top-langs/?username=Poohkao2026-beep&theme=tokyonight&hide_border=true&layout=compact&exclude_lang=javascript,css,html" alt="Top Languages" width="100%" />
      </td>
    </tr>
  </table>
</div>

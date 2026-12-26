<div align="center">
  <img src=".github/brand/logo-animated.svg" alt="poohkao.platforms" width="360">
  <h1>Poohkao Platforms</h1>
  <p><strong>C++20 systems work: bounded concurrent queues, memory ordering, and journal replay that gives the same result every time.</strong></p>
  <p>Both projects run sanitizers in CI, and PeakPulse's one-to-one queue is also model-checked. Every benchmark links to its machine, method and raw data. The projects are built with AI tools, credited in the commit history.</p>
  <p><a href="https://poohkao-platforms.vercel.app/"><strong>Website</strong></a> · <a href="docs/engineering-notes.md">Engineering notes</a> · <a href="mailto:poohkao2026@gmail.com">Email</a></p>
</div>

## At a glance

| Project | What it is | Status | Built with |
| --- | --- | --- | --- |
| [PeakPulse Core](#peakpulse-core--bounded-c20-queues) | Bounded SPSC and MPMC queues for passing messages between threads | Early-stage public library, MIT | C++20, CMake, GoogleTest, Google Benchmark, GenMC |
| [SET-PULSE Practice](#set-pulse-practice--journal-and-deterministic-replay) | Checksummed event journal with sequence checks and deterministic replay | Public learning project, offline, synthetic data | C++20, CMake, CRC32C |

## PeakPulse Core · Bounded C++20 queues

<img src="https://raw.githubusercontent.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore/main/.github/brand/logo.svg" alt="PeakPulse Core logo" width="56" align="left">

A dedicated single-producer, single-consumer queue and a general multi-producer ring in the style of Vyukov's bounded MPMC design. Storage is fixed up front, the queues don't allocate on push or pop, and full or empty is returned to the caller to retry, drop or back off. The MPMC ring is **not strictly lock-free**, and the [README explains why](https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore#queue-design). First tagged pre-release: [v0.1.0](https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore/releases/tag/v0.1.0), 25 Dec 2026, with every README claim tied to its evidence in a [claims table](https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore/blob/main/docs/claims.md).
<br clear="left">

| Shared 4-vCPU Linux VM, GCC 13.3 `-O3`, 13 Dec 2026, medians | Result |
| --- | ---: |
| SPSC queue, 1 producer → 1 consumer | 103.9 M items/s, about 9× the MPMC ring in the same run |
| MPMC ring vs `std::mutex` + `std::deque`, 1 → 1 | 4.66 vs 3.27 M items/s |
| MPMC ring vs mutex, 2 producers → 1 consumer | 4.32 vs 5.50 M items/s (the mutex wins here) |

- **Memory ordering:** GenMC model-checks the SPSC queue at small bounds under RC11, IMM, x86 TSO and ARMv8 and shows that each acquire and release is needed. The MPMC ring has no model check yet. A CI check reads the generated assembly for x86-64 and ARM64 and fails if an unneeded fence or a function call appears on the hot path.
- **Verification in CI:** ThreadSanitizer, ASan and UBSan on x86-64 and ARM64 Linux with GCC and Clang, an MSVC build on Windows, an allocation guard that aborts if either queue allocates on push or pop, and mutation checks that weaken atomic orders one at a time and require a test to fail.
- **A corrected benchmark:** the first latency table timed items from when they were sent, which hides queueing delay. The harness, rebuilt in commits by Claude, now times from when each item was due, with pinned cores and TSC timestamps. On the same kind of VM, with 2 producers and 1 consumer at half load, the ring's p99 is about 0.8 ms; at 1 M items/s, the SPSC queue's p50 from due time is about 0.6 µs ([raw results](https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore/blob/main/benchmarks/results/latency-linux-x86_64-2026-12-15/README.md)).
- **Measured against other queues:** on one shared VM, PeakPulse's SPSC queue moved fewer items per second than `moodycamel::ReaderWriterQueue` in every setup, and fewer than `rigtorp::SPSCQueue` with GCC. The [comparison](https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore/blob/main/benchmarks/results/compare-linux-x86_64-2026-12-23/README.md) is kept, and the README makes no speed claim against them.
- **Not yet run:** macOS arm64 ThreadSanitizer and mutation jobs have not had a GitHub runner since 15 Dec 2026, and nothing has been measured on bare metal.

**[Build and test](https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore#build-and-test)** · [Measured results and raw data](https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore#measured-results) · [Memory model](https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore/blob/main/docs/memory-model.md) · [Benchmark audit](https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore/blob/main/benchmarks/vm_audit_report.md)

## SET-PULSE Practice · Journal and deterministic replay

<img src="https://raw.githubusercontent.com/Poohkao2026-beep/set-pulse-practice/main/.github/brand/logo.svg" alt="SET-PULSE Practice logo" width="56" align="left">

Generate a synthetic event stream, write it to a CRC32C-framed journal, recover from damage, and confirm that two replays produce the same digest. There are no exchange feeds or trading strategies here; the planned SET-PULSE flagship is a separate design.
<br clear="left">

| Shared 4-vCPU Linux VM, GCC 13.3 `-O3`, 13 Dec 2026 | Median |
| --- | ---: |
| Ring, 1 producer → 1 consumer | 7.5 M items/s |
| Journal append, CRC32C framed | 2.3 M records/s |
| Journal recover + deterministic replay | 2.1 M records/s |
| Replays of a 1 M-trade journal with identical digest | 16 / 16 |

- **Damage costs only the damaged record:** a chaos check damages journals six ways (truncation, torn writes, and bit flips in a record, its CRC, its size field and the header) and kills a live ingest with SIGKILL. Its first run found 4 faults in 350 damaged journals; after the fix it finds none.
- **Known limits:** replay doesn't yet report whole records that are missing or out of order, and ingest can report success after a full disk cuts the file short. [Known issues](https://github.com/Poohkao2026-beep/set-pulse-practice/blob/main/docs/known-issues.md)
- **Verification in CI:** Release, ASan and UBSan, ThreadSanitizer, a golden-digest replay, corruption fixtures, clang-format and clang-tidy, with GCC and Clang.

**[Run a replay](https://github.com/Poohkao2026-beep/set-pulse-practice#run)** · [Benchmark method and raw output](https://github.com/Poohkao2026-beep/set-pulse-practice/blob/main/docs/performance/benchmarks.md) · [What each check proves](https://github.com/Poohkao2026-beep/set-pulse-practice/blob/main/docs/verification.md) · [Flagship design](https://poohkao-platforms.vercel.app/blog/set-pulse)

## Technical focus

- **Languages:** C++20 (atomics and the memory model, object lifetime, templates), C, Python for tooling.
- **Concurrency:** bounded queues, acquire and release ordering, false sharing and cache-line layout, contention, and the difference between atomic operations and progress guarantees.
- **Verification:** ThreadSanitizer, AddressSanitizer, UBSan, GenMC model checking, mutation testing, assembly checks.
- **Performance:** Google Benchmark, open-loop latency measurement without coordinated omission, pinned cores, `perf`, reporting spread and confidence intervals rather than single numbers.
- **Build and CI:** CMake presets, GCC, Clang and MSVC, GitHub Actions on Linux, macOS arm64 and Windows.

## How I work

- **Numbers come with a machine, a method and a spread.** Results from a shared VM are labelled as one data point, not a promise.
- **Limits sit next to claims.** If the code doesn't do something yet, the README says so.
- **Tests try to prove me wrong.** Sanitizers run in CI for both projects. PeakPulse adds model checking for its one-to-one queue and mutation checks for both queues.
- **AI gets credit.** GitHub Copilot and Claude wrote much of the code, tests and docs in these projects. The commit history records it.

The [engineering notes](docs/engineering-notes.md) go deeper on replay design, queue limits and the trade-offs behind each project.

## Connect

<div>
  <a href="https://poohkao-platforms.vercel.app/">
    <img src="https://img.shields.io/badge/Website-3D6B58?style=flat-square&logo=vercel&logoColor=white" alt="Website">
  </a>
  <a href="mailto:poohkao2026@gmail.com">
    <img src="https://img.shields.io/badge/Email-3D6B58?style=flat-square&logo=gmail&logoColor=white" alt="Email">
  </a>
  <a href="https://leetcode.com/u/OSKMOUNTAIN2027/">
    <img src="https://img.shields.io/badge/LeetCode-3D6B58?style=flat-square&logo=leetcode&logoColor=white" alt="LeetCode">
  </a>
</div>

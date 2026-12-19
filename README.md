<div align="center">
  <img src=".github/brand/logo-animated.svg" alt="poohkao.platforms" width="360">
  <h1>Poohkao Platforms</h1>
  <p><strong>I build calm study software for students, and C++20 concurrency and replay tools that are measured and tested in the open.</strong></p>
  <p>Every benchmark here links to its method and raw data, and every known limit is written down next to the claim.</p>
  <p><a href="https://poohkao-platforms.vercel.app/"><strong>Website</strong></a> · <a href="https://daybreak-study-planner.vercel.app/planner">Try Daybreak</a> · <a href="docs/engineering-notes.md">Engineering notes</a> · <a href="mailto:poohkao2026@gmail.com">Email</a></p>
</div>

## At a glance

| Project | What it is | Status | Built with |
| --- | --- | --- | --- |
| [Daybreak](#daybreak--study-planner-in-english-and-thai) | Study planner for students, in English and Thai | Web preview live; launch targeted for March 2027 | Next.js, React, IndexedDB |
| [PeakPulse Core](#peakpulse-core--bounded-c20-queues) | Bounded queues for passing messages between threads | Early-stage public library | C++20, CMake, GoogleTest, GenMC |
| [SET-PULSE Practice](#set-pulse-practice--journal-and-deterministic-replay) | Event journal with deterministic replay | Public learning project | C++20, CMake |

## Daybreak · Study planner in English and Thai

<img src="https://raw.githubusercontent.com/Poohkao2026-beep/Daybreak-study-planner/main/.github/brand/logo.svg" alt="Daybreak" width="340">

Daybreak helps students turn deadlines into a clear plan for today: what to study next, when to focus, and how much room is left before each deadline. Guest plans stay in the browser and can be backed up as JSON. Accounts and AI study support are optional, and AI support asks for consent first.

**[Open the live planner](https://daybreak-study-planner.vercel.app/planner)** · [Product page](https://poohkao-platforms.vercel.app/daybreak) · [ภาษาไทย](https://poohkao-platforms.vercel.app/daybreak/th) · [Launch film](https://youtu.be/jAtZK2XFjIM)

**On GitHub:** [Daybreak Launcher + Foundation](https://github.com/Poohkao2026-beep/Daybreak-study-planner) holds the launcher and the earlier Foundation edition. The launcher opens the hosted preview; that preview's source is private.

## PeakPulse Core · Bounded C++20 queues

<img src="https://raw.githubusercontent.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore/main/.github/brand/logo.svg" alt="PeakPulse Core logo" width="56" align="left">

A dedicated single-producer queue and a general multi-producer ring, with fixed storage and explicit full and empty results. The ring is **not strictly lock-free**, and the README explains why.
<br clear="left">

| Shared 4-vCPU Linux VM, 13 Dec 2026, medians | Result |
| --- | ---: |
| SPSC queue, 1 sender → 1 receiver | 103.9 M items/s, about 9× the MPMC ring in the same run |
| MPMC ring vs `std::mutex` + `std::deque`, 1 → 1 | 4.66 vs 3.27 M items/s |
| MPMC ring vs mutex, 2 producers → 1 consumer | 4.32 vs 5.50 M items/s (the mutex wins here) |

- **Correctness:** GenMC explores every execution the C++ memory model allows and shows each acquire and release in the SPSC queue is needed. CI runs ThreadSanitizer on Linux and macOS arm64, ASan and UBSan on Linux, and an MSVC build on Windows.
- **Correcting my own benchmark:** my first latency table timed items from when they were sent, which hides queueing delay. I rebuilt the harness to time from when each item was due. On the same kind of VM, the ring's p99 at half load is about 0.8 ms, and the queue's own hand-off is about 380 ns at p50.

**[Build and test](https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore#build-and-test)** · [Measured results and raw data](https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore#measured-results) · [Memory model](https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore/blob/main/docs/memory-model.md) · [Benchmark audit](https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore/blob/main/benchmarks/vm_audit_report.md)

## SET-PULSE Practice · Journal and deterministic replay

<img src="https://raw.githubusercontent.com/Poohkao2026-beep/set-pulse-practice/main/.github/brand/logo.svg" alt="SET-PULSE Practice logo" width="56" align="left">

Generate a synthetic event stream, write it to a checksummed journal, and confirm that two replays produce the same digest. It's a standalone exercise; the planned SET-PULSE flagship is a separate design.
<br clear="left">

| Shared 4-vCPU Linux VM, 13 Dec 2026 | Median |
| --- | ---: |
| Ring, 1 producer → 1 consumer | 7.5 M items/s |
| Journal recover + deterministic replay | 2.1 M records/s |
| Replays of a 1 M-trade journal with identical digest | 16 / 16 |
| ThreadSanitizer reports in CI | 0 |

**[Run a replay](https://github.com/Poohkao2026-beep/set-pulse-practice#run)** · [Benchmark method and raw output](https://github.com/Poohkao2026-beep/set-pulse-practice/blob/main/docs/performance/benchmarks.md) · [What the tests cover](https://github.com/Poohkao2026-beep/set-pulse-practice/blob/main/docs/foundation-notes.md) · [Flagship design](https://poohkao-platforms.vercel.app/blog/set-pulse)

## How I work

- **Numbers come with a machine, a method and a spread.** Results from a shared VM are labelled as one data point, not a promise.
- **Limits sit next to claims.** If the code doesn't do something yet, the README says so.
- **Tests try to prove me wrong.** Sanitizers, model checking and mutation checks run in CI, not just happy-path tests.

The [engineering notes](docs/engineering-notes.md) go deeper on replay design, queue limits, Daybreak's data boundaries, and Chropexlash, an agent-debugging concept.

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

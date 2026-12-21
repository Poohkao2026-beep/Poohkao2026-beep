<div align="center">
  <img src=".github/brand/logo-animated.svg" alt="poohkao.platforms" width="360">
  <h1>Poohkao Platforms</h1>
  <p><strong>C++20 systems for two jobs: passing work between threads within a fixed memory budget, and replaying recorded events after a failure.</strong></p>
  <p><a href="https://poohkao-platforms.vercel.app/"><strong>Website</strong></a> · <a href="docs/engineering-notes.md">Engineering notes</a> · <a href="mailto:poohkao2026@gmail.com">Email</a></p>
</div>

## PeakPulse Core · Pass work without growing the queue

<img src="https://raw.githubusercontent.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore/main/.github/brand/logo.svg" alt="PeakPulse Core logo" width="56" align="left">

Use a bounded C++20 queue when one thread produces work faster than another can consume it. PeakPulse allocates the queue storage up front and tells callers when it’s full so they can decide whether to retry, drop, or back off. It provides dedicated SPSC and general MPMC queues. The MPMC queue is **not strictly lock-free**.
<br clear="left">

**[Build and test](https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore#build-and-test)** · [SPSC model checking and assembly CI](https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore/blob/main/docs/memory-model.md) · [Benchmark audit and raw data](https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore/blob/main/benchmarks/vm_audit_report.md)

The SPSC model checks are bounded; they’re not an MPMC proof. In the shared-VM 2-producer/1-consumer run, the mutex baseline won on throughput. The audit explains why the old tail-latency numbers were too optimistic and how I fixed the measurement. These are not bare-metal results.

## SET-PULSE Practice · Replay a record of what happened

<img src="https://raw.githubusercontent.com/Poohkao2026-beep/set-pulse-practice/main/.github/brand/logo.svg" alt="SET-PULSE Practice logo" width="56" align="left">

Write a synthetic event stream to a checksummed journal, recover what’s readable after damage, and check that replay produces the same digest. This is an offline learning project, separate from the flagship SET-PULSE design. It uses no live exchange feeds.
<br clear="left">

**[Run a replay](https://github.com/Poohkao2026-beep/set-pulse-practice#run)** · [Corruption and replay checks](https://github.com/Poohkao2026-beep/set-pulse-practice/blob/main/docs/verification.md) · [Flagship design](https://poohkao-platforms.vercel.app/blog/set-pulse)

## GitHub stats

<div align="center">
  <img src="https://github-stats-extended.vercel.app/api?username=Poohkao2026-beep&theme=tokyonight&hide_border=true&show_icons=true" alt="GitHub Stats" width="460">
  <img src="https://github-stats-extended.vercel.app/api/top-langs/?username=Poohkao2026-beep&theme=tokyonight&hide_border=true&layout=compact&exclude_lang=javascript,css,html" alt="Top Languages" width="330">
</div>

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

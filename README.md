<div align="center">
  <img src="assets/poohkao-logo.svg" alt="Poohkao Platforms logo" width="300">
  <h1>Poohkao Platforms</h1>
  <p>I’m Poohkao. I build study software that respects students’ data, and C++ systems that record, replay and explain what happened, including when things go wrong.</p>
  <p><strong><a href="https://poohkao-platforms.vercel.app/">Explore Poohkao Platforms</a></strong> · <a href="docs/engineering-notes.md">Engineering notes</a></p>
</div>

## Selected work

### Daybreak · Live web preview

<img src="assets/daybreak.svg" alt="Daybreak. A little more structure. A little less pressure." width="340">

A study planner in English and Thai. Plan around deadlines, protect focus time, and see the workload ahead. No account needed: guest planning data stays in the browser and can be backed up as JSON, and AI help only runs with consent.

**[Open the live planner](https://daybreak-study-planner.vercel.app/planner)** · [Product page](https://poohkao-platforms.vercel.app/daybreak) · [ภาษาไทย](https://poohkao-platforms.vercel.app/daybreak/th) · [Launch film](https://youtu.be/jAtZK2XFjIM)

**On GitHub:** [Daybreak Launcher + Foundation](https://github.com/Poohkao2026-beep/Daybreak-study-planner) holds the open Foundation edition, covered by 85 end-to-end tests across mobile, tablet and desktop, and the launcher for the hosted planner. The hosted planner’s own source is not public.

### SET-PULSE Practice · Public C++20 project

Write a synthetic trade stream to a CRC32C-framed journal and replay it to a digest. The same journal always gives the same digest. Tear off the last record or flip a byte and recovery reports exactly what it lost. It’s a standalone exercise; the planned SET-PULSE flagship is a separate design.

**[See a replay](https://github.com/Poohkao2026-beep/set-pulse-practice#what-it-looks-like)** · [What the tests cover](https://github.com/Poohkao2026-beep/set-pulse-practice/blob/main/docs/foundation-notes.md) · [Flagship design](https://poohkao-platforms.vercel.app/blog/set-pulse)

### PeakPulse Core · Public C++20 library

Header-only, fixed-capacity MPMC and SPSC queues for passing messages between threads. CI checks exactly-once delivery of 10 million items, runs ThreadSanitizer and AddressSanitizer, and builds on Linux and Windows. The README explains why the MPMC queue isn’t strictly lock-free, and a test demonstrates it.

**[Use the queue](https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore#use-it)** · [Queue design](https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore#queue-design) · [Benchmark methodology](https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore/blob/main/docs/benchmarking.md)

## Engineering notes

I write down what a system guarantees, where it can fail, and what the tests actually prove. The [engineering notes](docs/engineering-notes.md) cover replay design, queue limitations, Daybreak’s data boundaries, and Chropexlash, an agent-debugging concept.

## GitHub activity

<div align="center">
  <table border="0">
    <tr>
      <td align="center" width="50%">
        <img src="https://github-stats-extended.vercel.app/api?username=Poohkao2026-beep&theme=tokyonight&hide_border=true&show_icons=true" alt="GitHub Stats" width="100%" />
      </td>
      <td align="center" width="50%">
        <img src="https://github-stats-extended.vercel.app/api/top-langs/?username=Poohkao2026-beep&theme=tokyonight&hide_border=true&layout=compact" alt="Top Languages" width="100%" />
      </td>
    </tr>
  </table>
</div>

## Connect

<div>
  <a href="mailto:poohkao2026@gmail.com">
    <img src="https://img.shields.io/badge/Email-3D6B58?style=flat-square&logo=gmail&logoColor=white" alt="Email">
  </a>
  <a href="https://leetcode.com/u/OSKMOUNTAIN2027/">
    <img src="https://img.shields.io/badge/LeetCode-3D6B58?style=flat-square&logo=leetcode&logoColor=white" alt="LeetCode">
  </a>
</div>

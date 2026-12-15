<div align="center">
  <img src=".github/brand/banner.png" alt="poohkao.platforms. Correctness first. Then speed." width="100%">
  <h1>Poohkao Platforms</h1>
  <p>I’m Poohkao. I build local-first study software and C++ tools for recording, replaying, and explaining system behavior.</p>
  <p><strong><a href="https://poohkao-platforms.vercel.app/">Explore Poohkao Platforms</a></strong> · <a href="docs/engineering-notes.md">Engineering notes</a></p>
</div>

## Selected work

### Daybreak · Live web preview

<img src="assets/daybreak.svg" alt="Daybreak. A little more structure. A little less pressure." width="340">

A study planner in English and Thai. Plan around deadlines, protect focus time, and see the workload ahead. Guest planning data stays in the browser and can be backed up as JSON.

**[Open the live planner](https://daybreak-study-planner.vercel.app/planner)** · [Product page](https://poohkao-platforms.vercel.app/daybreak) · [ภาษาไทย](https://poohkao-platforms.vercel.app/daybreak/th) · [Launch film](https://youtu.be/jAtZK2XFjIM)

**On GitHub:** [Daybreak Launcher + Foundation](https://github.com/Poohkao2026-beep/Daybreak-study-planner) contains the public launcher and an earlier edition. The launcher opens the current hosted planner; the public repo does not contain that planner’s source.

### SET-PULSE Practice · Public C++20 project

<img src="assets/setpulse.svg" alt="SET-PULSE Practice logo" width="56" align="left">

Generate a sample event stream, write it to a journal, and compare the digests from two replays. It’s a standalone exercise; the planned SET-PULSE flagship is a separate design.
<br clear="left">

| Measured on Linux, 13 Dec 2026 | Median |
| --- | ---: |
| Ring, 1 producer → 1 consumer | 7.5 M items/s |
| Journal recover + deterministic replay | 2.1 M records/s |
| Replays of a 1 M-trade journal with identical digest | 16 / 16 |
| ThreadSanitizer reports (now in CI) | 0 |

**[Run a replay](https://github.com/Poohkao2026-beep/set-pulse-practice#run)** · [What the tests cover](https://github.com/Poohkao2026-beep/set-pulse-practice/blob/main/docs/foundation-notes.md) · [Flagship design](https://poohkao-platforms.vercel.app/blog/set-pulse)

### PeakPulse Core · Public C++20 library

<img src="assets/peakpulse.svg" alt="PeakPulse Core logo" width="56" align="left">

A fixed-capacity queue for passing messages between threads. Inspect the Windows and Linux builds, how full and empty queues are handled, and why the implementation isn’t strictly lock-free.
<br clear="left">

| Measured on Linux, 13 Dec 2026 | Result |
| --- | ---: |
| SPSC queue, 1 sender → 1 receiver | 103.9 M items/s (about 9× the MPMC ring) |
| MPMC ring vs mutex queue, p99 at 50% load, 2 producers → 1 consumer | 17.9 µs vs 236.5 µs |
| MPMC ring vs mutex queue, throughput 1 → 1 | 4.66 vs 3.27 M items/s |

**[Build and test the queue](https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore#build-and-test)** · [Queue design](https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore#queue-design) · [Measured results](https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore#measured-results) · [Benchmark methodology](https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore/blob/main/docs/benchmarking.md)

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
<img src="https://github-stats-extended.vercel.app/api/top-langs/?username=Poohkao2026-beep&theme=tokyonight&hide_border=true&layout=compact&exclude_lang=javascript,css,html" alt="Top Languages" width="100%" />
      </td>
    </tr>
  </table>
</div>

## Connect

<div>
  <a href="https://mail.google.com/mail/?view=cm&fs=1&to=poohkao2026@gmail.com">
    <img src="https://img.shields.io/badge/Gmail-3D6B58?style=flat-square&logo=gmail&logoColor=white" alt="Gmail">
  </a>
  <a href="https://leetcode.com/u/OSKMOUNTAIN2027/">
    <img src="https://img.shields.io/badge/LeetCode-3D6B58?style=flat-square&logo=leetcode&logoColor=white" alt="LeetCode">
  </a>
</div>

<div align="center">
  <img src="assets/poohkao-logo.svg" alt="poohkao.platforms logo" width="360">

  <h1>Correctness first. Then speed.</h1>
  <p><strong>Systems engineering · Market data · Calm software</strong></p>
  <p>I’m Poohkao. I build C/C++ and Python systems with explicit contracts,<br>and local-first products that make the next step feel clear.</p>
  <p><a href="https://poohkao-platforms.vercel.app/">Explore Poohkao Platforms</a> · <a href="#selected-work">Selected work</a> · <a href="#engineering-principles">Engineering principles</a></p>

  <br><br>

  <a href="https://mail.google.com/mail/?view=cm&fs=1&to=poohkao2026@gmail.com">
    <img src="https://img.shields.io/badge/Gmail-3D6B58?style=flat-square&logo=gmail&logoColor=white" alt="Gmail">
  </a>
  <a href="https://leetcode.com/u/OSKMOUNTAIN2027/">
    <img src="https://img.shields.io/badge/LeetCode-3D6B58?style=flat-square&logo=leetcode&logoColor=white" alt="LeetCode">
  </a>
</div>

<br>

## Selected work

My work connects two priorities: predictable behavior inside the system and a clear experience for the person using it. [Poohkao Platforms](https://poohkao-platforms.vercel.app/) brings the products, technical direction, and roadmap together.

| Project | Focus | Status |
| :--- | :--- | :--- |
| **[SET-PULSE](https://poohkao-platforms.vercel.app/#setpulse)** | Deterministic market data ingestion and replay, designed around sequence integrity and a zero-allocation hot path. | Active design and build |
| **[PeakPulse Core](https://github.com/Poohkao2026-beep/Main1PeakPulseOrogenyCore)** | C++20 lock-free MPMC ring buffer and telemetry ingestion; the concurrency foundation for SET-PULSE. | Public source |
| **[Daybreak](https://poohkao-platforms.vercel.app/daybreak)** | A calm study planner that turns deadlines into one doable next step. | Public preview · English & Thai |

### SET-PULSE · Current focus

A replay engine should make its behavior explainable before its speed becomes a headline. SET-PULSE starts with the message model, sequence rules, journal format, and determinism contract.

- **Deterministic replay:** target byte-identical output when replaying the same journal.
- **Sequence integrity:** surface gaps and duplicates as explicit events.
- **Allocation discipline:** design the hot path around pre-sized pools and fixed-capacity rings.
- **Observability:** make lag, drops, and recovery visible through counters and telemetry.

These are design targets under development. Performance results will follow measured, reproducible benchmarks.

**Roadmap:** specification → ingestion and sequencing → journal and replay → benchmarks and public documentation.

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

</div>

<br>

<div align="center">

**[Try the planner](https://daybreak-study-planner.vercel.app/planner)**  ·  [Source](https://github.com/Poohkao2026-beep/Daybreak-study-planner)  ·  [Preview guide](https://github.com/Poohkao2026-beep/Daybreak-study-planner/blob/main/packages/planner-launcher/README.md)

</div>

<br>

## Daybreak · Calm software, practical purpose

A calm, local-first study planner for choosing the next task, protecting focus time, and reviewing progress.

<table>
<tr>
<td width="33%" valign="top">

### One next step
Today shows one realistic next action, with everything else quietly below it.

</td>
<td width="33%" valign="top">

### Protected focus
25, 50 or 90-minute sessions. Soft rain or brown noise plays only after you press start.

</td>
<td width="33%" valign="top">

### Room to think
Optional, consent-based AI study support. It explains and quizzes. It never writes your graded work.

</td>
</tr>
</table>

The core planner stores data in the browser with IndexedDB and supports offline use without an account. English and Thai interfaces make the same thoughtful workflow available in both languages.

<br>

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

- **Systems & concurrency:** C/C++20, memory management, lock-free queues, memory ordering, and cache-aware data structures.
- **Data pipelines:** ingestion, sequencing, journaling, and replay, with integrity and observability as design inputs.
- **Product engineering:** JavaScript, React, Next.js, and IndexedDB for accessible, local-first interfaces.
- **Ongoing practice:** algorithms and data structures on [LeetCode](https://leetcode.com/u/OSKMOUNTAIN2027/), supported by small, checked builds.

<br>

## Engineering principles

| Principle | In practice |
| :--- | :--- |
| **Correctness before speed** | Define behavior and failure conditions first; make performance claims only when measurements can be reproduced. |
| **Explicit contracts** | Document message formats, sequence rules, interfaces, and recovery expectations before adding complexity. |
| **Visible failure** | Surface gaps, drops, and recovery states so behavior can be investigated. |
| **Local-first ownership** | Keep core product workflows useful offline and make consent and data boundaries clear. |
| **Accessible interaction** | Treat readable interfaces, predictable behavior, and accessibility as design requirements. |
| **Evidence in the work** | Record the problem, the options, the decision, and the checks that support it. |

<br>

## Connect

For systems engineering, market data tooling, local-first products, or technical documentation, reach me at **[poohkao2026@gmail.com](mailto:poohkao2026@gmail.com)**.

Away from the terminal, I practice guitar. The approach carries over: steady progress, one chord—or one well-understood problem—at a time.

<br>

## GitHub activity

<div align="center">
  <table border="0">
    <tr>
      <td align="center" width="53%">
        <img src="https://github-stats-extended.vercel.app/api?username=Poohkao2026-beep&theme=tokyonight&hide_border=true&show_icons=true" alt="GitHub Stats" width="100%" />
      </td>
      <td align="center" width="59%">
<img src="https://github-stats-extended.vercel.app/api/top-langs/?username=Poohkao2026-beep&theme=tokyonight&hide_border=true&layout=compact&exclude_lang=javascript,css,html" alt="Top Languages" width="100%" />
      </td>
    </tr>
  </table>
</div>

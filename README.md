<h1 align="center">
  <img src="assets/matej-teply.png" width="14%" align="middle" alt="Portrait of Matěj Teplý" />
  <img src="assets/header.svg" width="66%" align="middle" alt="Matěj &quot;Majkey&quot; Teplý" />
</h1>
<p align="center"><b>AI Engineer &amp; Backend Developer · Open source contributor</b></p>

<p align="center">
  <a href="https://init-chat.majkeylab.workers.dev/"><img src="assets/portfolio.svg" alt="Portfolio" /></a><a href="https://www.linkedin.com/in/matejteply/"><img src="assets/linkedin.svg" alt="LinkedIn" /></a>
</p>

At **[OKsystem](https://www.oksystem.com/en)**, I build AI assistants that search company documents. I write the Python services that retrieve relevant passages and test whether the answers match the sources.

When an assistant gets an answer wrong, I want to know why. Did it miss the right document or misread the passage it found?

I study software engineering at **Tomas Bata University in Zlín**. Outside work, I build Android apps and play bass in WETHEGODS.

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/skills.svg" />
    <img src="assets/typing.svg" width="390" alt="Retrieval and evaluation, Python APIs, Kotlin for Android, audio processing" />
  </picture>
</p>

## Open source

Maintainers of **18 projects** have merged [more than 40 of my pull requests](https://github.com/search?q=author%3AMajkey25+is%3Apr+is%3Amerged+is%3Apublic+-user%3AMajkey25+-user%3AStudentTraineeCenter+-repo%3ASunkenInTime%2Ft3-themes&type=pullrequests).

- **[T3 Code](https://github.com/pingdotgg/t3code/pulls?q=is%3Apr+is%3Amerged+author%3AMajkey25)**: Loading earlier messages in one long thread took 24 seconds. The server was reading tool output that nobody had opened. Now it [skips it](https://github.com/pingdotgg/t3code/pull/62974). I also fixed [search in long logs](https://github.com/pingdotgg/t3code/pull/61409), [Read Aloud](https://github.com/pingdotgg/t3code/pull/62517), [JSX in attached code](https://github.com/pingdotgg/t3code/pull/62578), [Chinese and Korean diffs](https://github.com/pingdotgg/t3code/pull/65977) and [more](https://github.com/pingdotgg/t3code/pulls?q=is%3Apr+is%3Amerged+author%3AMajkey25).
- **[TONE3000](https://github.com/tone-3000/nam-a2-engine/pulls?q=is%3Apr+is%3Amerged+author%3AMajkey25)**: The A2 engine plays guitar amp models. On microcontrollers it now starts with [about 40 times fewer instructions](https://github.com/tone-3000/nam-a2-engine/pull/12). I also made it faster [on Windows](https://github.com/tone-3000/nam-a2-engine/pull/10) and [with Clang](https://github.com/tone-3000/nam-a2-engine/pull/17).
- **[music-metadata](https://github.com/Borewit/music-metadata/pulls?q=is%3Apr+is%3Amerged+author%3AMajkey25)**: I fixed the duration of some [AIFF](https://github.com/Borewit/music-metadata/pull/3131) recordings and a [WavPack](https://github.com/Borewit/music-metadata/pull/3208) parsing bug. I also sped up [MP4 chapters](https://github.com/Borewit/music-metadata/pull/3249), [MP4 headers](https://github.com/Borewit/music-metadata/pull/3256) and [AAC](https://github.com/Borewit/music-metadata/pull/3251).
- **[Nushell](https://github.com/nushell/nu_scripts/pulls?q=is%3Apr+is%3Amerged+author%3AMajkey25)**: Tab completion now knows [Bun](https://github.com/nushell/nu_scripts/pull/1335) commands, [pnpm](https://github.com/nushell/nu_scripts/pull/1342) scripts and [npm](https://github.com/nushell/nu_scripts/pull/1339) scripts in nested project folders.
- **[Oh My Zsh](https://github.com/ohmyzsh/ohmyzsh/pull/14365)**: If you cancelled the uninstall, your login shell could already have changed. The script now asks first.
- **[Pipenv](https://github.com/pypa/pipenv/pull/7164)**: With 600 packages already installed, `pipenv sync` dropped from 2.8 to 1.9 seconds.
- **[smart_open](https://github.com/piskvorky/smart_open/pull/1084)**: Reading a 4 MiB line in small pieces dropped from 537 to 5 milliseconds.
- **[pgcli](https://github.com/dbcli/pgcli/pull/1722)**: Processing 100 long queries from the history for autocompletion dropped from 322 to 20 milliseconds.

I added F# project highlighting to [bat](https://github.com/sharkdp/bat/pull/4256), ♯ and ♭ note names to [Tone.js](https://github.com/Tonejs/Tone.js/pull/1565) and network history by adapter name to [Argus](https://github.com/Ray-lea/Argus/pull/636). I also contributed to [spacetime](https://github.com/spencermountain/spacetime/pull/586), [python-didl-lite](https://github.com/StevenLooman/python-didl-lite/pulls?q=is%3Apr+is%3Amerged+author%3AMajkey25), [Morphe](https://github.com/search?q=org%3AMorpheApp+author%3AMajkey25+is%3Apr+is%3Amerged&type=pullrequests), [Piko](https://github.com/crimera/piko/pulls?q=is%3Apr+is%3Amerged+author%3AMajkey25) and the [ImageMagick](https://github.com/ImageMagick/Website/pull/191) docs.

[Proposals for many other projects](https://github.com/search?q=author%3AMajkey25+is%3Apr+is%3Aopen+draft%3Afalse+is%3Apublic+-user%3AMajkey25&type=pullrequests) are waiting for review, including [Excalidraw](https://github.com/excalidraw/excalidraw/pulls?q=is%3Apr+author%3AMajkey25), [Whisper](https://github.com/openai/whisper/pulls?q=is%3Apr+author%3AMajkey25), [Mermaid](https://github.com/mermaid-js/mermaid/pulls?q=is%3Apr+author%3AMajkey25), [jq](https://github.com/jqlang/jq/pulls?q=is%3Apr+author%3AMajkey25), [Jest](https://github.com/jestjs/jest/pulls?q=is%3Apr+author%3AMajkey25), [Rollup](https://github.com/rollup/rollup/pulls?q=is%3Apr+author%3AMajkey25) and [React Router](https://github.com/remix-run/react-router/pulls?q=is%3Apr+author%3AMajkey25).

## Selected work

**[SeliaScan](https://github.com/Majkey25/ScanIt)** is my Android document scanner. You can scan a stack of pages, extract text on your phone and mark up a PDF without uploading it.

[See SeliaScan in action](https://majkey25.github.io/ScanIt/) · [Latest release](https://github.com/Majkey25/ScanIt/releases/latest)

- **[Music Analyzer](https://github.com/Majkey25/music-analyzer)** started as my [STC](https://studentstc.cz/en) capstone. It turns recordings into sheet music and tabs for practice.
- **[Selia Weather](https://github.com/Majkey25/Selia-Weather)** shows where the latest radar observations end and the rain forecast begins.
- **[Intoniva](https://github.com/Majkey25/Intoniva)** is an Android tuner for guitar, bass and ukulele. It works entirely offline.
- **[CzechCore](https://github.com/Majkey25/CzechCore)** is an experimental Czech proofreader I [evaluated on 8,478 sentences](https://github.com/Majkey25/CzechCore/blob/main/docs/RESEARCH_REPORT.md).

[My repositories](https://github.com/Majkey25?tab=repositories&type=source)

## How I build

> AI does not remove the engineer. It changes where engineering effort goes.
>
> [My post on software engineering with AI agents](https://lnkd.in/p/duaqwHh9)

A PDF can look the same after editing and still lose its selectable text, form fields and digital signatures. SeliaScan's [PDF importer](https://github.com/Majkey25/ScanIt/blob/main/app/src/main/java/com/majkeylab/scanit/PdfImport.kt) turns pages into images for drawing and annotation. I made **Save copy** write a new PDF so the original stays intact.

## Career and education

<p align="center">
  <picture>
    <source media="(max-width: 1050px)" srcset="assets/career-mobile.svg" />
    <img src="assets/career-timeline.svg" alt="Mechanical engineering at SPŠ Zlín, Sep 2021 to May 2025. Azure programming at the Microsoft-supported Student Trainee Center, Nov 2022 to Feb 2025. AI and full-stack development at OKsystem, Jun 2025 to Feb 2027. Software engineering at UTB Zlín, Sep 2025 to May 2030 expected. Freelance AI safety and red teaming, May to Oct 2026. Incoming AI Product Manager at Seznam.cz, Feb 2027." />
  </picture>
</p>

## Music

I play bass and sing backing vocals in **[WETHEGODS](https://majkey25.github.io/WeTheGods/)**. I used to play in [Exhalace](https://exhalace.cz). I also play drums, guitar and saxophone, and collect vinyl records.

[Listen to WETHEGODS](https://open.spotify.com/artist/0t37G5AusfBBeHTv85jxj9) · [Instagram](https://www.instagram.com/_majkey_/)

<p align="center">
  <img src="assets/drums.webp" width="181" alt="Matěj Teplý playing drums on stage" />
  &nbsp;
  <a href="https://open.spotify.com/user/an3l6poe03o6g6htrdrs0hgjy"><img src="https://raw.githubusercontent.com/Majkey25/Majkey25/output/spotify.svg" width="300" alt="Recently played Spotify tracks" /></a>
</p>

## GitHub activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Majkey25/Majkey25/output/pacman-contribution-graph-dark.svg">
  <img src="https://raw.githubusercontent.com/Majkey25/Majkey25/output/pacman-contribution-graph.svg" alt="GitHub contribution activity for Majkey25" />
</picture>

[Portfolio](https://init-chat.majkeylab.workers.dev/) · [Support my work](https://www.buymeacoffee.com/majkey)

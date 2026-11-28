# Build, QA, playtest and profiling tooling: findings (run 2)

Researcher: Acolyte Build QA, standing in as an acolyte research slot. Date: 2026-11-28.
I opened every source marked `verified` in this run. Statements I did not confirm on a primary source are marked `unverified` or `[INFERENCE]`.
Nothing is carried over from `../gamedev-tooling-2026-11-28/findings/build-qa.md`. Several of that file's claims turned out wrong; see §2.6.

GitHub numbers (stars, latest release tag and date, last commit) were read from the github.com repo, releases/latest and commits pages on 2026-11-28. The unauthenticated GitHub API was already exhausted (0/60), so I did not use it.

---

## 1. Top picks (ranked) and what each changes in the epic

**Headline.** The epic has no build, test or capture coverage, yet its acceptance criteria already depend on them:

- DM-637 c5 and c7 require "engine screenshots" and "engine viewport screenshots or short capture". No ticket says how an agent produces them.
- DM-657 c4 requires "actual engine build logs" from "supported game builds". No ticket names the build entry points beyond "identify and record".

Unity and Epic now both ship agent-grade, first-party command surfaces for build, test, play and capture: Unity CLI 1.x with `com.unity.pipeline`, and Unreal RunUAT/Gauntlet plus the Automation `-ReportExportPath` JSON. That makes a small, engine-agnostic **Game QA sprint** cheap and high-leverage. It is sketched as NEW-S below. I recommend it as a separately usable increment, placed **before** the Artis sprint. Its capture harness is what Artis's own acceptance (c5/c7) and the DM-657 build guard need. Reordering is the Magos's call; it can also run as Sprint 4.

| Rank | Tool / approach | Verdict | Epic change |
|---|---|---|---|
| 1 | **Unity CLI 1.x + `com.unity.pipeline`** (`unity build`, `unity test`, `unity command editor.playmode …`, `unity status`, `unity mcp` with `capture_game_view`/`capture_scene_view`) | **ADOPT** | **DM-645 Q7** and **DM-649**: pin `>=1.1.0 <2` and record the test/build/playmode/capture commands. **DM-657**: the Unity supported build entry point is `unity build --target StandaloneWindows64 --output-path …` or `--profile`. **NEW-S2/S3** use it for evidence. |
| 2 | **Unreal RunUAT `BuildCookRun` + Automation `-ExecCmds="Automation RunTest …;Quit" -ReportExportPath` + Gauntlet `RunUnreal -test=UE.BootTest / UE.EditorAutomation / UE.TargetAutomation`** | **ADOPT** | **DM-657**: the UE supported build entry point is BuildCookRun. **NEW-S1/S2**: boot test and automation report parsed into the evidence summary. |
| 3 | **Engine-agnostic run-and-capture harness** (new DM skill and scripts): engine-native deterministic capture first (Godot `--write-movie --fixed-fps --quit-after`; Bevy `CI_TESTING_CONFIG` Screenshot events; Unity `capture_game_view`), then OS capture (`ffmpeg -f gdigrab -i title=<window>`), then logs | **ADOPT** (as NEW-S3) | NEW ticket. Fills DM-637 c5/c7 and gives every later sprint agent-captured visual evidence of the real game surface. |
| 4 | **Windows-MCP** (`CursorTouch/Windows-MCP`, MIT): screenshot plus OS-level click/type/shortcut into any running game window | **TRIAL** | NEW-S3 fallback driver for packaged builds with no in-engine driver. A uv-tool capability, so it fits the epic's uv extension. Restrict it with `--tools`. |
| 5 | **Visual regression: pixelmatch (ISC, npm, has a CLI)**, plus engine-native comparators where present (UE Screenshot Comparison Tool, Unity Graphics Test Framework `ImageAssert`) | **TRIAL** | NEW-S4. Baseline and diff of harness screenshots with tolerance. pixelmatch is npm-first, which fits Capabilities directly. |
| 6 | **Godot headless export + gdUnit4 / GUT** (JUnit XML) | **TRIAL** | NEW-S2 adapter for Godot. The epic detects Godot (DM-640) but nothing exercises it. |
| 7 | **Bevy `bevy_dev_tools::ci_testing`** (`CI_TESTING_CONFIG` RON: Screenshot, NamedScreenshot, AppExit, screen recording) + `cargo test` | **TRIAL** | NEW-S2/S3 adapter for Bevy. |
| 8 | **Sentry game SDKs** (Unity 4.13.0, Unreal 1.27.0, Godot 2.5.1; MIT) + **Sentry MCP** (FSL-1.1-Apache-2.0); free Developer plan | **TRIAL** (opt-in per folder) | NEW-S5 (optional): crash capture during agent playtests, read back over MCP. It edits project plugins, so it needs the same confirm/revert pattern as DM-649. |
| 9 | **Perf capture via engine-native flags**: UE `-trace=… -tracefile=…` (.utrace); Unity `-profiler-log-file x.raw -profiler-capture-frame-count N`; Unity Performance Testing package | **TRIAL** | NEW-S5: capture perf artifacts beside the screenshots. Budget gating is a later epic. |
| 10 | **RenderDoc** (MIT, v1.47; `renderdoccmd capture/replay/thumb`, Python API) | **TRIAL** | NEW-S5 optional GPU frame capture on the GPU machine (D3D11/12, Vulkan, GL). |
| 11 | **Tracy** (BSD-3-Clause, v0.15.0, `capture/` and `csvexport/` tools) | **WATCH** | Useful for Bevy and custom engines; it requires instrumenting the game. Not epic scope now. |
| 12 | **PIX `pixtool.exe`** (Microsoft, free) | **WATCH** | D3D12-only, Windows-only; RenderDoc covers the agent case. |
| 13 | **AltTester** (SDK GPL-3.0; CLI and AI extension need AltTester Desktop with a compatible licence) | **WATCH** | Strong agent CLI (find/click/press). GPL instrumentation and a paid tier for headless/CLI use put it outside a free, app-installed capability. |
| 14 | **GameDriver** (commercial; MCP server since 2026.08; Unity, Unreal, Godot) | **WATCH** | Commercial, portal download. Out of scope for an app-installed capability. |
| 15 | **GameCI** (`game-ci/unity-builder` v6.0.0 → `game-ci/cli`) | **WATCH** | Only relevant if the person wants GitHub-hosted Unity builds. It needs Unity credentials as repo secrets, and the epic's acceptance runs locally on the GPU machine. |
| 16 | **Airtest** (Apache-2.0) / **Poco** | Airtest **WATCH**, Poco **REJECT** | Airtest's image-recognition Windows driver is superseded for DM by Windows-MCP plus vision agents. Poco's last release was Jan 2024. |
| 17 | **Unity ML-Agents** (Apache-2.0, `release_23_tag`) | **REJECT** for this epic | RL training is not playtesting evidence: Unity-only, training-heavy. |
| 18 | **Horde / BuildGraph** | Horde **REJECT**, BuildGraph **WATCH** | Horde is studio infrastructure (Perforce-centric, needs EpicGames GitHub access). BuildCookRun is enough for DM. |
| 19 | **VLM screenshot judging** (VideoGameQA-Bench, NeurIPS 2025 D&B) | **TRIAL as advisory only** | The reviewer may use a vision model on harness screenshots. Pixel diffs and engine reports stay the gate. |

### NEW-S: Game QA sprint sketch ("build, test, run and capture")

**Goal.** In a detected Unity, Unreal or Godot folder on the GPU machine (Bevy optional), any agent can build the game, run its tests, launch the build, drive it briefly, and attach screenshots, a short video, logs and a normalized test summary as evidence. All of it uses first-party engine tooling.

**Entry.**
- Sprint 1 approved.
- GPU machine with UE 5.8 and Unity 6.3 installed.
- Capabilities epic complete for the Windows-MCP and ffmpeg installs. The engine-bundled parts need no installer, so that criterion could be dropped if installs are limited to detection of existing tools.

**Usable deliverable.** "Ask any agent in a game folder to build and smoke-test the game and you get a pass/fail summary plus real screenshots and video of the running build."

#### NEW-S1: Investigate the game QA toolchain on the GPU machine (decision record, no product code)

- **Scope.** For each engine, record the exact command, exit codes and output paths:
  - Unity: `unity build`, `unity test` (NUnit XML), `unity command editor.playmode start`, `unity status --format json` (`frameCount`, `playerLoopTicking`), `unity mcp` `capture_game_view`.
  - UE: `RunUAT BuildCookRun -build -cook -pak -stage`, `RunUAT RunUnreal -test=UE.BootTest`, `UnrealEditor-Cmd … -ExecCmds="Automation RunTest …;Quit" -ReportExportPath=…`, and an in-game screenshot console command.
  - Godot: `godot --headless --export-release`, gdUnit4 and GUT CLIs, `--write-movie`.
  - Bevy: `CI_TESTING_CONFIG`.
  - Windows-MCP `Screenshot` against a packaged windowed build.
  - `ffmpeg -f gdigrab -i title=…`.
  - Also pick the Unity and UE pre-build hook locations DM-657 needs.
- **Tests.**
  1. startingCondition: fresh Unity 6.3 project with Pipeline installed. action: `unity test --format json` (or `unity command run_tests`). expectedResult: an NUnit XML path and a pass count are reported. verificationMethod: command output and XML excerpt in the decision record.
  2. startingCondition: fresh UE 5.8 Blank C++ project. action: BuildCookRun, then `RunUnreal -test=UE.BootTest`. expectedResult: a staged build exists and Gauntlet reports success. verificationMethod: UAT log excerpt.
  3. startingCondition: a packaged windowed build running. action: Windows-MCP `Screenshot`, then ffmpeg gdigrab 5 s. expectedResult: a PNG and an MP4 of the game window, non-black. verificationMethod: files attached and inspected.

#### NEW-S2: `game-qa` skill plus build/test adapters with a normalized report

- **Scope.**
  - A Skitarii-extension skill (and generic text for non-OMP chats via the DM-641 paragraph) with per-engine scripts that build and run tests.
  - Parse NUnit XML (Unity), UE automation `index.json`, and JUnit XML (gdUnit4/GUT) into `qa-evidence/<run>/summary.json` with fields `{engine, command, exitCode, tests:{passed,failed,skipped}, failures[], logPath}`.
  - Engine detection comes from DM-640.
  - No writes outside `qa-evidence/`, which is gitignored like `reference_corpus/`.
- **Tests.**
  1. startingCondition: NUnit, UE JSON and JUnit fixture files. action: parser unit tests. expectedResult: identical summary shapes and correct counts. verificationMethod: vitest.
  2. startingCondition: a fixture with a failing test. action: parse. expectedResult: `failures[]` names the test and message. verificationMethod: vitest.
  3. startingCondition: Unity 6.3 fixture with one EditMode test on the GPU machine. action: the skill's test command. expectedResult: `summary.json` shows 1 passed. verificationMethod: file attached.

#### NEW-S3: Run-and-capture harness (screenshots, video, logs as DM evidence)

- **Scope.** A `game-run` script that:
  - launches the packaged build windowed at a fixed resolution (Unity `-screen-width/-screen-height -logFile`, UE `-windowed -ResX -ResY -log`, Godot `--resolution`, Bevy env);
  - waits for a readiness signal (log marker, `unity status --until-ready`, or a timeout);
  - captures N screenshots, engine-native first, then Windows-MCP or a gdigrab single frame;
  - records a short gdigrab clip and collects logs;
  - optionally replays a small scripted input list through Windows-MCP (`Click`, `Type`, `Shortcut`);
  - writes `qa-evidence/<run>/manifest.json`. The orchestrator and reviewer guides attach these through `add_attachment` / `evidence.attachments`.
- **Tests.**
  1. startingCondition: a fake game exe fixture that prints a ready marker and opens a window. action: `game-run`. expectedResult: the manifest lists ≥1 PNG, 1 video, and 1 log with sizes > 0. verificationMethod: unit test with injected capture backends, plus a manual run on the GPU machine.
  2. startingCondition: the game never prints the ready marker. action: `game-run --timeout 30`. expectedResult: exit non-zero, the process is killed, logs are kept. verificationMethod: test.
  3. startingCondition: UE 5.8 and Unity 6.3 packaged fixtures. action: `game-run`. expectedResult: non-black screenshots of the actual game window. verificationMethod: PNGs attached and independently reviewed.

#### NEW-S4: Visual baseline and diff

- **Scope.** `qa-evidence` baselines per scene/camera; pixelmatch (npm, ISC) compare with a threshold; a diff PNG on failure. Use engine-native comparators (UE Screenshot Comparison Tool, Unity Graphics Test Framework) only when the project already uses them.
- **Tests.**
  1. startingCondition: identical PNGs. action: compare. expectedResult: 0 differing pixels, pass. verificationMethod: vitest.
  2. startingCondition: PNG with a 10×10 changed block. action: compare at threshold 0.1. expectedResult: fail with a diff PNG written. verificationMethod: vitest.
  3. startingCondition: two harness captures of the same UE scene with TAA. action: compare at the default tolerance. expectedResult: pass. verificationMethod: GPU-machine evidence.

#### NEW-S5 (optional): Crash and perf artifacts

- **Scope.**
  - Per-folder opt-in Sentry SDK setup (Unity/Unreal/Godot) with the DM-649-style confirm/revert edit, plus a Sentry MCP server entry.
  - `game-run --perf` adds UE `-trace=default -tracefile=<path>` or Unity `-profiler-log-file <path>.raw -profiler-capture-frame-count N`, and stores the artifacts in the manifest.
- **Tests.**
  1. startingCondition: a fixture project. action: enable Sentry. expectedResult: the plugin/package edit is shown, applied, and revert restores the bytes. verificationMethod: unit test.
  2. startingCondition: UE fixture. action: `game-run --perf`. expectedResult: a `.utrace` > 0 bytes listed in the manifest. verificationMethod: GPU-machine evidence.

**Sprint acceptance (sketch).**
- In UE 5.8, Unity 6.3 and Godot 4.7 fixtures on the GPU machine, an agent runs build, test and run-and-capture, and attaches `summary.json`, ≥3 screenshots and a ≤10 s clip of the running packaged game. The reviewer inspects them independently.
- A deliberately failing test and a deliberately changed scene each produce a failed summary or diff with the cause named.

---

## 2. Stale or wrong items in the current epic (with evidence)

1. **"Unity CLI is new" (Risks) and the Unity CLI pin in DM-645 Q7 / DM-649 are stale.**
   - Unity CLI 1.0.0 shipped on **2026-11-12** (release notes) and was announced GA with `com.unity.pipeline` out of beta at Unite Tokyo on **2026-11-17**. 1.1.0 followed on **2026-11-25**.
   - Unity commits to "commands, flags and output stay compatible across 1.x releases".
   - Pin `>=1.1.0 <2`. Each release publishes `SHA256SUMS.asc` (GPG) for checksum pinning.
   - Sources: https://unity.com/the-unity-cli-1.0-is-here and https://docs.unity.com/en-us/unity-cli/release-notes/2026/november.md (verified).
2. **"Unity deprecated its in-Editor MCP in favour of the Unity CLI + Pipeline" is incomplete.**
   - The CLI itself has `unity mcp` ("Starts a Model Context Protocol (MCP) server for AI agents, or configures agent clients to use it").
   - It supports `--tools` / `--exclude-tools` filtering and has `capture_game_view` / `capture_scene_view` tools.
   - DM-646's per-chat MCP overlay can therefore deliver Unity over MCP too, not just CLI.
   - Source: https://docs.unity.com/en-us/unity-cli/reference/editor-project-commands.md, plus the September/October 2026 release notes (verified).
3. **The Unity CLI does not fit the Capabilities installers the epic plans** (npm, archive, uv).
   - The CLI is installed by Unity Hub, or via `irm https://unity.com/install.ps1 | iex`, winget (MSIX), Homebrew, deb/rpm or AppImage.
   - It requires `unity auth login` (browser) or a service account.
   - Usage analytics are on by default, with an env-var opt-out.
   - DM-649 should **detect** the Hub-installed CLI first, and DM-645 Q9 should list a winget/installer-script descriptor kind if DM installs it.
   - Sources: https://docs.unity.com/en-us/unity-cli/use-unity-cli.md and https://docs.unity.com/en-us/unity-cli/data-collection-privacy-controls.md (verified).
4. **DM-637 c5/c7 and DM-638 c5 require engine screenshots or captures, but no ticket provides a capture method.**
   - Unity: `unity mcp` capture tools. Its fallback is "an OS-level screenshot of the entire desktop when the Editor's main thread does not respond". That fallback can leak other windows into evidence, so the harness should disable it or crop to the game window.
   - Unreal: Unreal MCP. Its screenshot tools are not verified by me; see Engine Bridges.
   - Packaged builds: Windows-MCP / gdigrab.
   - Gap filled by NEW-S3.
5. **DM-657 leaves "supported editor/build commands" open; they can be named now.**
   - Unity: `unity build --target StandaloneWindows64 --output-path Build/MyGame.exe` works without `--execute-method` (1.0.0-beta.4 notes, verified), or `--profile` for Unity 6 Build Profiles.
   - UE: `RunUAT BuildCookRun -project=… -platform=Win64 -configuration=Development -build -cook -pak -stage` (Gauntlet docs, verified).
   - The pre-build hook types (Unity `IPreprocessBuildWithReport`, a UE UAT/BuildGraph pre-step) are **unverified** this run.
6. **The prior run's build-qa.md (leads) contains errors I could check:**
   - "Unity Profiler CLI (NEW Nov 2026) `unity-cli profiler capture`": no `profiler` command appears in the Unity CLI editor/project reference or in my scan of the Aug–Nov release notes. A profiler-analysis claim exists only on a third-party news site (Kynris), so it is `unverified`.
   - "GameCI v4 current": `unity-builder` latest is **v6.0.0** (2026-09-10), a thin wrapper over `game-ci/cli`.
   - "gdUnit4 v6.2.x": accurate (v6.2.3).
   - "ML-Agents v19.x (April 2026)": the latest tag is `release_23_tag`.
   - The "Unreal Insights CLI" source was a third-party skills.sh page.
7. **UE 5.9 Preview exists (Preview 2, 2026-11-09).**
   - Unreal MCP there "launches automatically with the editor … expands its toolsets to support rendering, source control, profiling, debugging, gameplay testing …".
   - Known issue UE-412135: Toolset plugins are off by default, so agents see no tools until `AllToolsets` is enabled in the `.uproject`.
   - It is a preview, so **keep UE 5.8** as the epic pin. If the person moves to 5.9, DM-649's `.uproject` edit must also enable `AllToolsets`.
   - Source: https://forums.unrealengine.com/t/preview-2-unreal-engine-5-9-preview/2852840 (verified).
8. **The Unity "Build Server license now covers agents and automation … run agents on a headless Editor or in a container".**
   - This is relevant if DM ever runs Unity headless on a build box. The person's Personal licence on their own machine is unaffected [INFERENCE].
   - Source: https://unity.com/the-unity-cli-1.0-is-here (verified).

---

## 3. Evidence table per tool

### 3.1 Unity CLI 1.x + com.unity.pipeline: ADOPT

| Field | Value |
|---|---|
| Name + URL | https://docs.unity.com/en-us/unity-cli/reference/editor-project-commands.md ; https://unity.com/the-unity-cli-1.0-is-here ; https://docs.unity.com/en-us/unity-cli/unity-pipeline/unity-pipeline-package.md |
| What it does | Native `unity` binary: install editors; `build` (batch mode, profiles, `build run`); `test` (Edit/Play mode, NUnit report; `watch test` re-runs `--affected`); `recompile`; `command` (forward to a running Editor through Pipeline's local HTTP API); `status` (live state; `frameCount`/`playerLoopTicking` in Play mode); `mcp` (MCP server with `capture_game_view`/`capture_scene_view`, `run_tests`, `--tools` filter); `skill install`. |
| Agent surface | CLI with json/ndjson/tsv output and documented exit codes; MCP; local HTTP (Pipeline, port shown as 7800 in the docs screenshot) |
| License | Proprietary Unity terms (no SPDX). Requires a Unity account sign-in. `Unity-Technologies/skills` is under the Unity Companion License (verified LICENSE.md). |
| Maintenance | 1.0.0 on 2026-11-12, 1.1.0 on 2026-11-25 (release notes); 17+ betas since July 2026 |
| Platform | Windows/macOS/Linux native binary; Pipeline needs Editor 6.0+ |
| Cost | Free (with Unity licence) |
| Fit | DM-645 Q7, DM-649, DM-657, NEW-S1/S2/S3 |
| Risks | Telemetry on by default (env opt-out). The capture fallback grabs the whole desktop, a privacy risk for evidence. Pipeline package edits `Packages/manifest.json` (already gated in DM-649). An unknown-Editor lock is hardened in 1.1.0. |
| Confidence | verified |

### 3.2 Unreal Automation + RunUAT/Gauntlet: ADOPT

| Field | Value |
|---|---|
| Name + URL | https://dev.epicgames.com/documentation/unreal-engine/run-automation-tests-in-unreal-engine?lang=en-US ; https://dev.epicgames.com/documentation/en-us/unreal-engine/running-gauntlet-tests-in-unreal-engine |
| What it does | `-ExecCmds="Automation RunTest <filter>;Quit"`, `-ReportExportPath` (JSON + HTML), `-ResumeRunTest`. Gauntlet `RunUAT RunUnreal -test=UE.BootTest / UE.EditorAutomation / UE.TargetAutomation -build=editor or <packaged>`; it checks crashes, asserts and fatal errors, and supports `-ResumeOnCriticalFailure`. BuildCookRun produces the staged build. |
| Agent surface | CLI (UAT .bat / Editor-Cmd), JSON report |
| License | Unreal Engine EULA (engine-bundled) |
| Maintenance | Docs pages are now labelled UE 5.9 docs; Gauntlet run page verified |
| Platform | Windows primary (Linux/Mac supported by UAT); `-nullrhi` for no-GPU test runs (seen in a forum command line, not in the docs: secondhand) |
| Cost | Free |
| Fit | DM-657 build entry point; NEW-S1/S2 |
| Risks | C++ project needed for custom Gauntlet nodes; long cook times |
| Confidence | verified |

### 3.3 Unreal Screenshot Comparison Tool: TRIAL (engine-native visual regression)

| Field | Value |
|---|---|
| URL | https://dev.epicgames.com/documentation/unreal-engine/screenshot-comparison-tool-in-unreal-engine |
| What it does | Functional Screenshot Test Actor; ground truth in source control; tolerance presets (Zero/Low/Medium/High/Custom; Low by default "because … Temporal Anti-Aliasing") |
| Agent surface | Runs through Automation (CLI); approval is GUI (Screenshot Browser) |
| License / cost | UE EULA, free |
| Fit | NEW-S4 when a project uses functional tests |
| Risks | Approving new ground truth is GUI-centric |
| Confidence | verified |

### 3.4 Unreal Insights tracing: TRIAL

| Field | Value |
|---|---|
| URL | https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-insights-reference-in-unreal-engine-5 |
| What it does | `-trace=<channels>`, `-tracefile=<file>`, `-tracehost=<ip>`, `-statnamedevents`; console `Trace.File`, `Trace.Start`, `Trace.Stop`; output `.utrace` under `Saved/Profiling` |
| Agent surface | CLI flags; headless CSV export (`-OpenTraceFile -NoUI -AutoQuit …`) per the Epic KB article https://dev.epicgames.com/community/learning/knowledge-base/lwx6/unreal-engine-unreal-insights-automated-trace-analysis-and-csv-export. Its body did not render for me (JS), so the exporter command names are **secondhand** (search snippet). |
| License / cost | UE EULA, free |
| Fit | NEW-S5 |
| Confidence | verified for capture flags; secondhand for CSV export |

### 3.5 Unity Test Framework CLI, Profiler flags, Performance Testing, Graphics Test Framework: ADOPT (UTF) / TRIAL (others)

| Field | Value |
|---|---|
| URLs | https://docs.unity3d.com/Packages/com.unity.test-framework@1.4/manual/reference-command-line.html ; https://docs.unity.com/en-us/engine/6000.3/manual/analysis/profiler/command-line-arguments ; https://docs.unity3d.com/Packages/com.unity.test-framework.performance@3.1/manual/index.html ; https://docs.unity3d.com/Packages/com.unity.testframework.graphics@8.9/manual/index.html |
| What | UTF: `-runTests -batchmode -projectPath … -testResults <xml> -testPlatform EditMode/PlayMode/<BuildTarget>`, NUnit XML; "no common definition for exit codes", so parse the XML. Profiler: `-profiler-enable`, `-profiler-log-file x.raw`, `-profiler-capture-frame-count N` (players), `-profiler-maxusedmemory`. Perf package: measure profiler markers in Editor and players (its compat table lists up to 2023.2 → 3.0.3; Unity 6 support **unverified**). Graphics TF: `ImageAssert.AreEqual` against reference images (8.9.1-exp.1, experimental). |
| Agent surface | CLI; XML reports |
| License / cost | Unity packages, free |
| Fit | NEW-S2 (UTF via `unity test`), NEW-S4/S5 |
| Risks | Graphics TF is an experimental package; reading `.raw` profiler data needs the Editor |
| Confidence | verified |

### 3.6 Godot headless export, `--write-movie`, gdUnit4, GUT: TRIAL

| Field | Value |
|---|---|
| URLs | https://docs.godotengine.org/en/stable/tutorials/editor/command_line_tutorial.html (stable = 4.7 docs) ; https://github.com/godot-gdunit-labs/gdUnit4 ; https://github.com/bitwes/Gut |
| What | `godot --headless --path … --export-release <preset> <path>`; `--write-movie <file.avi or .png>` forces `--fixed-fps`, with `--quit-after N` frames for deterministic video evidence; `--log-file`, `--print-fps`. gdUnit4: GDScript + C#, Scene Runner simulates mouse/keyboard/touch/input actions, Command Line Tool, HTML + JUnit XML. GUT: GDScript tests, CLI, JUnit XML. |
| License | gdUnit4 MIT (GitHub spdx); GUT MIT (`addons/gut/LICENSE.md`); Godot MIT (well known, not re-opened: `unverified` this run) |
| Maintenance | gdUnit4 v6.2.3 (2026-11-01), last commit 2026-11-22, 1.3k stars. GUT releases/latest v9.6.1 (2026-07-09); README lists v9.7.1 for Godot 4.7; 2.8k stars. |
| Platform | All desktop; `--headless` disables rendering, so use a windowed run for capture [INFERENCE from "--display-driver headless"] |
| Fit | NEW-S2/S3 Godot adapter |
| Confidence | verified |

### 3.7 Bevy CI testing plugin: TRIAL

| Field | Value |
|---|---|
| URL | https://raw.githubusercontent.com/bevyengine/bevy/main/crates/bevy_dev_tools/src/ci_testing/mod.rs and `config.rs` |
| What | Reads a RON file from `CI_TESTING_CONFIG` (default `ci_testing_config.ron`). Events by frame: `Screenshot`, `ScreenshotAndExit`, `NamedScreenshot`, `AppExit`, `StartScreenRecording`/`StopScreenRecording`, camera moves, `Custom`. Fixed frame time via `TimeUpdateStrategy::ManualDuration`. Included in DefaultPlugins when the `bevy_ci_testing` feature is on. |
| License | MIT OR Apache-2.0 (LICENSE-MIT and LICENSE-APACHE verified) |
| Maintenance | releases/latest v0.20.1 |
| Fit | NEW-S3 Bevy adapter (deterministic screenshots with no OS capture) |
| Risks | Requires building with the feature flag |
| Confidence | verified |

### 3.8 Windows-MCP: TRIAL

| Field | Value |
|---|---|
| URL | https://github.com/CursorTouch/Windows-MCP |
| What | MCP server for Windows UI. Tools include Screenshot, Snapshot (UI tree), Click, Type, Scroll, Move, Shortcut, App launch, PowerShell, Process, Clipboard, Registry. Access tiers: relaxed (direct input, default), balanced (+PowerShell, launch, kill), strict. Has `--tools` / `--exclude-tools` allow-lists. |
| Agent surface | MCP (stdio via `uvx windows-mcp serve`, or HTTP with OAuth) |
| License | MIT (LICENSE.md verified) |
| Maintenance | v0.9.0 (2026-11-22), last commit 2026-11-28, 12.3k stars |
| Platform | Windows 10/11; Python 3.14+ |
| Cost | Free |
| Fit | NEW-S3 fallback input/screenshot driver for packaged builds of any engine. Installs as a uv tool, which fits the uv descriptor from DM-645 Q9. |
| Risks | Arbitrary code execution if PowerShell/Registry stay enabled, so DM should launch it with `--tools "Screenshot,Click,Type,Shortcut,Move,Scroll"` or similar. Telemetry is on unless `ANONYMIZED_TELEMETRY=false`. Games using raw input or exclusive fullscreen may ignore synthetic input; run windowed [INFERENCE]. It drives the real desktop, so it cannot run beside the person's live session without contention. |
| Confidence | verified |

### 3.9 ffmpeg gdigrab window capture: ADOPT (as a harness backend)

| Field | Value |
|---|---|
| URL | https://ffmpeg.org/ffmpeg-devices.html#gdigrab |
| What | "Win32 GDI-based screen capture device"; `-i title=<window title>` or `hwnd=` captures a single window; `draw_mouse`, `framerate` options |
| License | LGPL/GPL depending on build (well known; the build licence was not checked this run: `unverified`) |
| Fit | NEW-S3 video clip and frame grabs |
| Risks | GDI capture of D3D12/Vulkan flip-model windows may be black on some drivers [INFERENCE]; `ddagrab` (Desktop Duplication) is the alternative, listed on the same page index |
| Confidence | verified (docs) |

### 3.10 pixelmatch / odiff: TRIAL (pixelmatch preferred)

| Field | Value |
|---|---|
| URLs | https://github.com/mapbox/pixelmatch ; https://github.com/dmtrKovalenko/odiff |
| What | pixelmatch: pixel diff with anti-aliasing detection; npm package with a `pixelmatch` CLI bin. odiff: native fast diff, npm `odiff-bin` with prebuilt binaries and a server mode. |
| License | pixelmatch ISC (package.json); odiff MIT |
| Maintenance | pixelmatch v8.0.0 (2026-10-06), last commit 2026-11-24, 7.0k stars. odiff v4.5.0 (2026-07-23), last commit 2026-10-13, 3.3k stars. |
| Fit | NEW-S4. pixelmatch is pure JS and npm-first, so it fits Capabilities as-is, or it can simply be a DM dependency. |
| Confidence | verified |

### 3.11 Sentry for games + Sentry MCP: TRIAL (opt-in)

| Field | Value |
|---|---|
| URLs | https://docs.sentry.io/platforms/unreal/ ; https://docs.sentry.io/platforms/unity/ ; https://github.com/getsentry/sentry-unity ; https://github.com/getsentry/sentry-unreal ; https://github.com/getsentry/sentry-godot ; https://github.com/getsentry/sentry-mcp ; https://sentry.io/pricing/ |
| What | Unreal: automatic crash capture on Windows UE 5.2+ (Native SDK, minidumps), screenshot-on-crash (`AttachScreenshot`), experimental Session Replay. Unity: C# errors with IL2CPP line numbers, native crashes, screenshot and view-hierarchy attachments. Sentry MCP (also a CLI): `search_errors`/`search_issues` etc., which need an LLM key; stdio mode works for self-hosted. |
| License | SDKs MIT. sentry-mcp **FSL-1.1-Apache-2.0** (source-available, non-compete; becomes Apache-2.0 later). |
| Maintenance | sentry-unity 4.13.0 (2026-11-13); sentry-unreal 1.27.0 (2026-11-25); sentry-godot 2.5.1 (2026-11-12) |
| Cost | Developer plan $0: one user, 5k errors, MCP access (pricing page) |
| Fit | NEW-S5 optional |
| Risks | Sends crash data and possibly PII/screenshots to sentry.io; minidumps may contain sensitive data (Sentry's own warning). It edits project plugins, so it needs a confirm/revert step. |
| Confidence | verified |

### 3.12 RenderDoc: TRIAL

| Field | Value |
|---|---|
| URL | https://github.com/baldurk/renderdoc ; https://renderdoc.org/docs/python_api/index.html ; https://renderdoc.org/docs/in_application_api.html |
| What | GPU frame capture/replay. `renderdoccmd` commands (from `renderdoccmd.cpp` on v1.x): capture, inject, replay, thumb, convert, extract, embed, remoteserver, test, version, vulkanlayer, capaltbit. Python module `renderdoc` (standalone) and `qrenderdoc`. In-app API `TriggerCapture`, `StartFrameCapture`, `SetCaptureFilePathTemplate`. |
| License | MIT (LICENSE.md) |
| Maintenance | v1.47 (2026-10-31), last commit 2026-11-28, 11.4k stars |
| Platform | Windows/Linux (D3D11/12, Vulkan, GL) |
| Fit | NEW-S5 optional, GPU machine only |
| Risks | Injection into the game process; captures are large |
| Confidence | verified |

### 3.13 Tracy: WATCH

| Field | Value |
|---|---|
| URL | https://github.com/wolfpld/tracy |
| What | Frame/sampling profiler with CPU, GPU (D3D11/12, Vulkan, Metal, WebGPU…) and memory profiling, and screenshot attribution. The repo has `capture/` (headless capture) and `csvexport/` tools. |
| License | BSD-3-Clause (LICENSE) |
| Maintenance | v0.15.0 (2026-11-05), last commit 2026-11-27, 17.2k stars; Windows x64 binaries as `.7z` |
| Fit | Custom engines and Bevy (Rust bindings, third-party) |
| Risks | Requires instrumenting the game |
| Confidence | verified |

### 3.14 PIX pixtool: WATCH

| Field | Value |
|---|---|
| URL | https://devblogs.microsoft.com/pix/pixtool/ |
| What | CLI: launch Win32/UWP for GPU capture, take/open captures, list GPU counters, save the event list with timing/counters to CSV, extract the screenshot to PNG, save render targets |
| License | Microsoft proprietary, free (licence terms not opened: `unverified`) |
| Platform | Windows, D3D12 |
| Confidence | verified (features) |

### 3.15 AltTester: WATCH

| Field | Value |
|---|---|
| URLs | https://github.com/alttester/AltTester-Unity-SDK ; https://alttester.com/docs/desktop/latest/pages/alttester-cli.html ; https://alttester.com/pricing/ |
| What | The SDK instruments a Unity/Unreal build. The `alttester` CLI (from Desktop 2.3.2) has connect, find (name/tag/path), click/tap/press, a state snapshot to file or JSON, and an AI extension. |
| License | Unity SDK GPL-3.0 (LICENSE). Pro gives non-GPL SDKs. Lite is free only for studios under €500k revenue, "GUI mode only". The CLI requires Desktop "with a compatible license". |
| Maintenance | SDK 2.4.1 (2026-11-12), 128 stars |
| Fit | Not for an app-installed free capability. The GPL SDK sits inside the game build. |
| Confidence | verified |

### 3.16 GameDriver: WATCH

| Field | Value |
|---|---|
| URLs | https://gamedriver.ai/technology ; https://gamedriver.ai/blog/2026/august/gamedriver-mcp-server |
| What | In-game plugin (compiled out of release builds), NUnit tests, Test Assistant with an MCP server (Claude), input record/replay. Unity 6.3/6.4, UE 5.8, Godot. |
| License / cost | Commercial; pricing not opened (third-party site claims a free tier under $100k: `secondhand`) |
| Confidence | verified (capabilities) |

### 3.17 GameCI: WATCH

| Field | Value |
|---|---|
| URLs | https://github.com/game-ci/unity-builder ; https://github.com/game-ci/unity-builder/releases ; https://game.ci/docs/github/activation ; https://github.com/game-ci/cli |
| What | GitHub Actions for Unity build/test in Docker. v6.0.0 (2026-09-10) is a thin wrapper around `game-ci/cli`; v5.0.1/v4.8.2 fixed the Unity 6.6+ shm issue. Personal licence: `.ulf` from Hub plus `UNITY_LICENSE`/`UNITY_EMAIL`/`UNITY_PASSWORD` as repo secrets. Pro uses a serial; licensing server supported. |
| License | MIT ("Not affiliated with Unity Technologies") |
| Maintenance | unity-builder 1,116 stars; unity-test-runner v4.3.2; game-ci/cli v0.1.77 (2026-11-22), 22 stars |
| Fit | Only for cloud CI. DM acceptance is local. Unity's announced "Linux containerized Editor" may supersede the Docker images [INFERENCE]. |
| Risks | Unity account password stored as a GitHub secret |
| Confidence | verified |

### 3.18 Airtest / Poco: WATCH / REJECT

| Field | Value |
|---|---|
| URLs | https://github.com/AirtestProject/Airtest ; https://github.com/AirtestProject/Poco |
| What | Airtest: image-recognition automation with `--device "Windows:///?title_re=…"`, HTML reports with screen recording. Poco: UI-hierarchy access via engine SDKs. |
| License | Apache-2.0 (both) |
| Maintenance | Airtest v1.4.3 (2025-12-04), 9.7k stars; Poco v1.0.94 (2024-01-08), 2.0k stars (stale) |
| Confidence | verified |

### 3.19 Unity ML-Agents: REJECT (for this epic)

Source: https://github.com/Unity-Technologies/ml-agents. Apache-2.0 (LICENSE.md), latest tag `release_23_tag`, last commit 2026-10-29, 19.9k stars. RL training toolkit; no evidence-capture value. Confidence: verified.

### 3.20 Horde: REJECT

Source: https://dev.epicgames.com/documentation/unreal-engine/horde-in-unreal-engine. Studio services (build automation for "large Perforce repositories", Gauntlet results frontend, analytics); the MSI requires EpicGames GitHub access. Confidence: verified.

### 3.21 Unreal MCP in UE 5.9 Preview: WATCH (cross-reference Engine Bridges)

Source: https://forums.unrealengine.com/t/preview-2-unreal-engine-5-9-preview/2852840. The toolsets include "profiling, debugging, gameplay testing"; UE-412135 has the toolsets off by default. Confidence: verified (announcement); tool names not checked.

### 3.22 VideoGameQA-Bench: reference for VLM screenshot judging

Source: https://arxiv.org/abs/2505.15952 (NeurIPS 2025 Datasets and Benchmarks). It covers visual unit testing, visual regression, glitch detection and bug-report generation. Code and data are released. Use it to justify VLM review as advisory, not as a gate. Specific accuracy numbers were not re-read: `unverified`. Confidence: verified (abstract).

---

## 4. Leads not verified

- Unity Pipeline 1.0.0-pre.1 "saved Profiler captures / CLI profiler analysis" (https://kynris.com/news/unity-pipeline-1-0-0-pre-1-adds-cli-profiler-analysis-and-scene-previews): third-party only. Check `unity command --tag` for profiler commands on the GPU machine in NEW-S1.
- Unreal Insights headless CSV exporter command names (KB page body did not render).
- Unity `IPreprocessBuildWithReport` and the UE pre-build hook placement for DM-657.
- Backtrace (https://github.com/backtrace-labs/backtrace-unity, MIT, 3.17.1 seen 2026-11-05): service pricing and free tier not opened.
- GameDriver pricing (third-party claim of a free "Ambassador" tier).
- `-nullrhi` for headless UE test runs (seen only in a forum post).
- Godot and ffmpeg binary licences (well known, not re-opened this run).
- Microsoft Playwright MCP (Apache-2.0, v0.0.86, 40.3k stars, verified repo page) for web-engine games (Phaser/three.js): not assessed further. DM's existing webreel/dev3000 capabilities may already cover browser capture.

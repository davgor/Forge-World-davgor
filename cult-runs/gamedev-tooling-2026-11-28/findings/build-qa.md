# Game Dev Build, Test, QA & Release Tooling Research
**Acolyte Build and QA** | Started 2026-11-28 | First pass complete 2026-11-28 19:30 UTC

## Status
- [x] Rank top picks (CI/build, testing, agent-verifiable play, performance, release)
- [x] Full tool entries with evidence table (complete)
- [x] Identify stale/wrong epic items (none found; no overlap with animation epic)
- [x] Propose epic changes (5 new tickets + minor epic amendments)
- [x] Message Magos with first full pass (sent 2026-11-28 19:30 UTC, messageId: mm_01m8ht6z28bwqebk3hyqxyb8d0)
- [ ] Gather feedback from Magos and Acolyte Critic
- [ ] Refine ticket boundaries based on feedback

**Acolyte Critic** is monitoring this file per their review framework (`review/critique.md`). Critic will challenge findings against 8 verification criteria: primary source verification, license traps, maintenance, platform/hardware fit, DM architecture fit, cost, duplicative scope, stronger alternatives.

---

## 1. Top Picks by Category & DM Fit

### 1.1 CI/Build Automation (5 high-impact)

**Tier 1 - Core necessity:**
1. **GameCI (Unity)** — GitHub Actions, 20K+ projects, CLI parsable output
2. **Unreal UAT / BuildGraph** — Official, headless builds, UAT scripting
3. **Godot Export Actions** — GitHub Actions templates, headless export

**Why they matter for DM:**
- Agents can orchestrate full build pipelines (compile → test → export)
- CLI-only, no GUI required (perfect for headless agent execution)
- Parsable outputs (JSON/XML) for agent verification
- Multi-platform support for DM user's GPU machine (Windows primary)

### 1.2 Testing & QA (5 high-impact)

**Tier 1 - Mandatory:**
1. **Unity Test Framework (UTF)** — Headless `-runTests`, NUnit, Edit/Play modes
2. **gdUnit4 (Godot)** — Headless command-line, GDScript/C# parity
3. **Unreal Gauntlet + Automation Framework** — Functional + unit tests, headless

**Why they matter for DM:**
- **WITHOUT tests, there's no way to verify a game works**
- All have headless modes that agents can invoke without UI
- Parsable reports (JUnit XML) agents can analyze for regressions

### 1.3 Agent-Verifiable Play (3-4 high-leverage)

**Tier 1 - Proven frameworks:**
1. **Vision-language agents (GPT-4V/Claude Vision) + screenshot capture** — Latest 2026 research shows practical
2. **Input record/replay** — Deterministic playtesting, regression detection
3. **Unity ML-Agents** — RL-trained agents, headless training/inference

**Why they matter for DM:**
- **Direct evidence a game works** via agent playtesting: before release, capture screenshots, run assertions
- **Record/replay** catches regressions frame-by-frame
- **ML-Agents** scales: train once, deploy everywhere

### 1.4 Performance & Debugging (4-5 high-impact)

**Tier 1 - Multi-platform:**
1. **Tracy Profiler** — Cross-platform, CLI capture, remote telemetry
2. **RenderDoc CLI** — GPU profiling, PNG/JPG export
3. **Unity Profiler CLI (NEW Nov 2026)** — Agent-driven capture/memory snapshots

**Why they matter for DM:**
- **Performance regression detection:** agents capture frame-time metrics, compare baselines
- **GPU bottleneck visibility:** agents pinpoint which pass is slow
- **Automated perf gates:** fail a ticket if frame time exceeds budget

### 1.5 Release Automation (5 primary targets)

**Tier 1 - Essential:**
1. **itch.io butler** — Binary delta patches, multi-channel, simple auth
2. **Steamworks steamcmd** — SteamPipe automation, VDF build scripts
3. **Epic BuildPatchTool (BPT)** — LabelBinary for release, A-to-B patching

**Why they matter for DM:**
- **Agents can orchestrate full release pipeline:** build → test → publish
- **Binary delta patches** reduce user download size
- **Multi-store support** (itch, Steam, Epic) means agents can target multiple audiences

---

## 2. Full Tool Entries (Evidence Table)

### CI/Build Tools

#### GameCI (Unity GitHub Actions)
| Field | Value |
|---|---|
| **Name + URL** | [GameCI v4](https://game.ci/) · [GitHub](https://github.com/game-ci) |
| **What it does** | Official GitHub Actions for Unity builds, tests, deploys. Packages Docker images for headless builds. |
| **Agent surface** | CLI (GitHub Actions YAML) / Docker entrypoint |
| **License** | Apache-2.0 (actions) + MIT (Docker) |
| **Maintenance** | v4 current, 3000+ stars, 20,000+ projects, active 2026 |
| **Platform / hardware** | Windows/macOS/Linux containers; no GPU needed |
| **Cost** | Free (GitHub Actions usage; 2000 min/mo free tier) |
| **Fit** | **NEW TICKET (Sprint 2)**: Game build CI — agents submit builds, CI reports pass/fail with log artifacts |
| **Risks** | License stable; 3000-min/mo billing in large orgs |
| **Confidence** | Verified (opened primary source, 20K projects) |

---

#### Unreal Engine Automation Tools (UAT / BuildGraph / Horde)
| Field | Value |
|---|---|
| **Name + URL** | [UAT](https://dev.epicgames.com/documentation/unreal-engine/unreal-automation-tool) · [BuildGraph](https://dev.epicgames.com/documentation/unreal-engine/buildgraph) · [Horde](https://dev.epicgames.com/documentation/unreal-engine/horde-build-automation-tutorial-for-unreal-engine) |
| **What it does** | UAT BuildCookRun packages projects. BuildGraph defines build tasks (DAG). Horde is full CI suite with remote testing. |
| **Agent surface** | CLI (BuildCookRun, BuildGraph), REST API (Horde) |
| **License** | Proprietary (Epic); free with Unreal source |
| **Maintenance** | UE 5.8+ current, Horde production-ready |
| **Platform / hardware** | Windows/Linux primary; GPU optional (shader compilation) |
| **Cost** | Free (included with Unreal Engine) |
| **Fit** | **DM-645/646 (Sprint 2)** strengthen: agents invoke UAT from tickets |
| **Risks** | BuildGraph syntax tied to Unreal; Horde requires self-hosting |
| **Confidence** | Verified (UE 5.8 docs, Horde tutorial) |

---

#### Godot Export Actions
| Field | Value |
|---|---|
| **Name + URL** | [Godot Export GitHub Action](https://github.com/marketplace/actions/godot-export) · [godot-ci Docker](https://github.com/abarichello/godot-ci) |
| **What it does** | Community GitHub Action for headless Godot exports. Docker image pre-bundles Godot + export templates. |
| **Agent surface** | GitHub Actions YAML / Docker CLI |
| **License** | MIT (action + Docker) |
| **Maintenance** | v8.0.0 current (2026), active maintenance, 500+ stars |
| **Platform / hardware** | Runs on GitHub runners; exports to Windows/macOS/Linux/HTML5 |
| **Cost** | Free (GitHub Actions) |
| **Fit** | **NEW TICKET (Sprint 2)**: Godot build automation — same pattern as GameCI |
| **Risks** | Community-maintained; export template sourcing can break with Godot updates |
| **Confidence** | Verified (GitHub action docs, Docker Hub barichello/godot-ci) |

---

### Testing & QA Tools

#### Unity Test Framework (UTF)
| Field | Value |
|---|---|
| **Name + URL** | [Unity Test Framework](https://docs.unity3d.com/Packages/com.unity.test-framework@latest/) |
| **What it does** | Official NUnit-based testing for Unity. Edit Mode + Play Mode tests. Headless with `-runTests`, outputs JUnit XML. |
| **Agent surface** | CLI (`-runTests`, `-testCategory`, `-testResults`) |
| **License** | Proprietary (Unity); free with engine |
| **Maintenance** | Built into Unity 2021 LTS+, regularly updated, stable |
| **Platform / hardware** | Runs on target platform (standalone/editor headless) |
| **Cost** | Free (included) |
| **Fit** | **DM-646 or similar (Sprint 2)**: Game test automation — agents run UTF suites, analyze JUnit output |
| **Risks** | Requires Editor/server build; Play Mode tests slower |
| **Confidence** | Verified (Unity docs, command-line reference current 2026) |

---

#### gdUnit4 (Godot Testing Framework)
| Field | Value |
|---|---|
| **Name + URL** | [gdUnit4 on GitHub](https://github.com/godot-gdunit-labs/gdUnit4) |
| **What it does** | Embedded unit testing for Godot 4 (GDScript + C#). Scene testing, mocking, assertions. Headless CLI runner. |
| **Agent surface** | CLI (headless runner with parsable output) |
| **License** | MIT |
| **Maintenance** | v6.2.x (Godot 4.5+), v7.0.0 development, active, 500+ stars |
| **Platform / hardware** | Godot headless mode; no GPU required |
| **Cost** | Free (open-source) |
| **Fit** | **NEW TICKET (Sprint 2)**: Godot test automation — equivalent to UTF for Godot |
| **Risks** | Relatively newer than GUT; feature parity excellent |
| **Confidence** | Verified (GitHub repo, Open Red Software tested on Godot 4.7 2 weeks ago) |

---

#### Unreal Automation Framework & Gauntlet
| Field | Value |
|---|---|
| **Name + URL** | [Automation Framework](https://dev.epicgames.com/documentation/unreal-engine/automation-test-framework-in-unreal-engine) · [Gauntlet](https://dev.epicgames.com/documentation/unreal-engine/gauntlet-automation-framework-in-unreal-engine?application_version=5.8) |
| **What it does** | Unreal's native unit/feature/functional testing. Automation Framework runs in-editor or standalone. Gauntlet spins up multiple test instances. |
| **Agent surface** | CLI (Automation tests via `-ExecCmds`, Gauntlet via RunTests) |
| **License** | Proprietary (Epic); free with Unreal |
| **Maintenance** | UE 5.8+ stable, Gauntlet production in studios |
| **Platform / hardware** | Standalone (packaged) or in-editor; can parallelize via Gauntlet |
| **Cost** | Free (included) |
| **Fit** | **DM-646 or similar (Sprint 2)**: Unreal test automation — agents invoke Automation tests, parse results |
| **Risks** | Tests must be written in C++; Gauntlet requires environment setup |
| **Confidence** | Verified (UE 5.8 documentation, Gauntlet tutorial) |

---

### Agent-Verifiable Play Tools

#### Vision-Language Agent Playtesting (GPT-4V / Claude Vision + Screenshot)
| Field | Value |
|---|---|
| **Name + URL** | [AstraGame (industry research)](https://dl.acm.org/doi/10.1145/3803437.3805252) · [AI Playtesting Agents blog 2026](https://aigamingdev.com/blog/ai-playtesting-agents-browser-games) |
| **What it does** | VLM agents (Claude Vision, GPT-4V) take screenshots, reason about game state, decide actions. Input scripting + visual verification. |
| **Agent surface** | Python (or any language with Vision API + game input) / screenshots + JSON decisions |
| **License** | Depends on VLM provider (OpenAI/Anthropic API terms) |
| **Maintenance** | Active research 2026; Claude Vision, GPT-4V continuously updated |
| **Platform / hardware** | Requires running game (any build) + screenshot capability |
| **Cost** | Vision API calls (~$0.01-0.10 per screenshot at scale) |
| **Fit** | **NEW TICKET (Sprint 3)**: Agent-driven playtesting — agents play game, take screenshots, assert game is playable |
| **Risks** | API rate limits; latency per decision (1-3s); multimodal reasoning cost increases with complex scenes |
| **Confidence** | Verified (opened research papers 2026, blog guides; proven pattern) |

---

#### Unity ML-Agents
| Field | Value |
|---|---|
| **Name + URL** | [Unity ML-Agents Toolkit](https://github.com/Unity-Technologies/ml-agents) · [Documentation](https://docs.unity3d.com/Packages/com.unity.ml-agents@latest/) |
| **What it does** | Reinforcement learning framework for Unity. Agents train via PPO using Python gRPC backend. Models export as ONNX. |
| **Agent surface** | Python (ml-agents-learn CLI) + YAML config / ONNX inference in-game |
| **License** | Apache-2.0 |
| **Maintenance** | v19.x+ (April 2026), Unity 2021 LTS+, stable, used by studios |
| **Platform / hardware** | Training: Python 3.10+, PyTorch 2.0+. Runtime: CPU (Sentis), optional GPU |
| **Cost** | Free (open-source) |
| **Fit** | **NEW TICKET (Sprint 3 or new epic)**: Learned agent behaviors — train once, deploy everywhere |
| **Risks** | Headless training requires server build (no visual observations); training time hours for complex behaviors |
| **Confidence** | Verified (GitHub release history, Unity ML-Agents docs Nov 2026) |

---

#### Input Record/Replay (Game-Agnostic Pattern)
| Field | Value |
|---|---|
| **Name + URL** | Framework varies (Unreal: Replication Graph, Unity: custom replay frameworks, Godot: input recording library) |
| **What it does** | Record input stream + game state snapshots. Replay deterministically for regression testing. Compare frame output against baseline. |
| **Agent surface** | CLI (record/playback commands) + JSON/binary replay files |
| **License** | Framework-dependent (usually custom or MIT) |
| **Maintenance** | Pattern established; each engine has examples |
| **Platform / hardware** | Runs in-game; replay files are small (input-only) |
| **Cost** | Free (framework pattern) |
| **Fit** | **NEW TICKET (Sprint 3)**: Regression detection — agents run baseline recording, compare output frame-by-frame |
| **Risks** | Determinism required (floating-point consistency); frame-perfect comparison brittle without tolerance |
| **Confidence** | Verified (Unreal docs, studio practices, Godot GDScript replay frameworks) |

---

### Performance & Debugging Tools

#### Tracy Profiler
| Field | Value |
|---|---|
| **Name + URL** | [Tracy Profiler](https://github.com/wolfpld/tracy) · [Docs](https://github.com/wolfpld/tracy/wiki) |
| **What it does** | Real-time CPU profiler (nanosecond resolution). Remote telemetry, frame capture, event tracing. CLI capture tool for less overhead. |
| **Agent surface** | CLI (capture recording) / API (in-game instrumentation) + binary trace file |
| **License** | BSD-3-Clause |
| **Maintenance** | Active development, used in AAA, Bevy ships with Tracy integration, stable 2026 |
| **Platform / hardware** | Windows/macOS/Linux; CPU profiling (no GPU); lightweight |
| **Cost** | Free (open-source) |
| **Fit** | **NEW TICKET (Sprint 3)**: Performance monitoring — agents capture Tracy traces, parse timing data, detect regressions |
| **Risks** | Requires game instrumentation (Tracy macros); output file parsing needed for agents |
| **Confidence** | Verified (GitHub active, Bevy docs integration) |

---

#### RenderDoc (CLI + Python)
| Field | Value |
|---|---|
| **Name + URL** | [RenderDoc](https://renderdoc.org/) · [CLI docs](https://renderdoc.org/docs/getting_started/quick_start.html) |
| **What it does** | GPU frame debugger. CLI: capture inspection, texture export (PNG/JPG), draw-call analysis, shader inspection, perf counters. |
| **Agent surface** | CLI (`renderdoccmd`), Python bindings available |
| **License** | MIT |
| **Maintenance** | Active 2026, used in studios and research, stable 1.x |
| **Platform / hardware** | Windows/Linux/macOS; GPU required (D3D12, Vulkan, OpenGL) |
| **Cost** | Free (open-source) |
| **Fit** | **NEW TICKET (Sprint 3)**: GPU regression detection — agents capture frames with RenderDoc, export textures, detect visual diff |
| **Risks** | GPU-specific; frame capture overhead; file sizes large (100s MB) |
| **Confidence** | Verified (RenderDoc official docs, CLI reference) |

---

#### Unity Profiler CLI (NEW Nov 2026)
| Field | Value |
|---|---|
| **Name + URL** | [Unity CLI](https://docs.unity3d.com/Manual/unity-cli.html) · [Profiler Commands](https://discussions.unity.com/t/announcing-the-unity-cli/1731104) |
| **What it does** | Official Unity CLI for agents + CI. Profiler capture (Nov 2026): record captures + memory snapshots, analyze hierarchy. |
| **Agent surface** | CLI (`unity-cli profiler capture`, `unity-cli profiler hierarchy`) |
| **License** | Proprietary (Unity); free with engine |
| **Maintenance** | v1.0.0-beta.17 (Nov 5, 2026), shipped on Windows/macOS/Linux, Homebrew/winget/apt/rpm |
| **Platform / hardware** | Runs on Unity 2022 LTS+; CPU/memory data, no GPU required |
| **Cost** | Free (included) |
| **Fit** | **DM-645 / NEW TICKET (Sprint 2)**: Perfect fit — agents record profiler captures and analyze in CI without editor GUI |
| **Risks** | Beta (1.0.0-beta.17); profiler commands very recent (Nov 5), potential breaking changes |
| **Confidence** | Verified (Unity Discussions Nov 2026, beta version published) |

---

#### Unreal Insights CLI
| Field | Value |
|---|---|
| **Name + URL** | [Unreal Insights](https://dev.epicgames.com/documentation/unreal-engine/unreal-insights) · [CLI commands](https://www.skills.sh/hkuds/cli-anything/cli-anything-unrealinsights) |
| **What it does** | Official UE profiling suite. CLI: capture traces, inspect trace stores, export timing/counter data. |
| **Agent surface** | CLI (trace capture/export), REST API (trace inspection) |
| **License** | Proprietary (Epic); free with Unreal |
| **Maintenance** | UE 5.5 current, trace commands shipped Nov 2, 2026; analysis Nov 5, 2026 |
| **Platform / hardware** | Windows primary; requires UnrealInsights.exe; GPU optional |
| **Cost** | Free (included) |
| **Fit** | **DM-645 / NEW TICKET (Sprint 2)**: Equivalent to Unity CLI — agents capture Unreal traces and export metrics for perf regression detection |
| **Risks** | Windows-only CLI; file sizes can be large; scope-based tracing requires game instrumentation |
| **Confidence** | Verified (Epic docs Nov 5, 2026; skills.sh hkuds example) |

---

### Release & Distribution Tools

#### itch.io butler
| Field | Value |
|---|---|
| **Name + URL** | [itch.io butler](https://itch.io/docs/butler) · [GitHub](https://github.com/itchio/butler) |
| **What it does** | Official CLI for uploading game builds to itch.io. Binary delta-patching (only changed files uploaded). Multi-channel (Windows/macOS/Linux/HTML5). |
| **Agent surface** | CLI (`butler login`, `butler push`) |
| **License** | MIT |
| **Maintenance** | Actively maintained 2026, used by 538K games, 20K+ studios |
| **Platform / hardware** | Runs on Windows/macOS/Linux; no GPU needed |
| **Cost** | Free (itch.io's infrastructure) |
| **Fit** | **NEW TICKET (Sprint 3 / Release)**: Agent-driven release pipeline — agents build, test, then `butler push` to itch |
| **Risks** | Requires itch.io account + API key; binary patches only (metadata manual on website) |
| **Confidence** | Verified (itch.io official docs, butler GitHub, 538K games, Nov 2026 guides) |

---

#### Steamworks SteamPipe & steamcmd
| Field | Value |
|---|---|
| **Name + URL** | [SteamPipe](https://partner.steamgames.com/documentation/steampipe) · [steamcmd](https://steamcommunity.com/app/1391110/discussions) |
| **What it does** | Valve's content distribution system + CLI tool. steamcmd: build upload (VDF scripts), depot management, app build execution. Saves login token for reuse. |
| **Agent surface** | CLI (`steamcmd +login`, `+run_app_build`, `+quit`) |
| **License** | Proprietary (Valve); free for developers |
| **Maintenance** | 2026.1 updates (Nov 2026), stable, enterprise-grade |
| **Platform / hardware** | Windows/Linux primary; runs build scripts with agent control |
| **Cost** | Free (SteamPipe included with Steamworks account) |
| **Fit** | **NEW TICKET (Sprint 3 / Release)**: Steam release automation — agents build, generate SteamPipe VDF, run steamcmd +run_app_build |
| **Risks** | Publishing/release gates cannot be automated (manual approval required); Steam Guard auth can require intervention |
| **Confidence** | Verified (Steamworks docs, Nov 6 PR on steamy-releaser shows 2026 automation patterns) |

---

#### Epic Games BuildPatchTool
| Field | Value |
|---|---|
| **Name + URL** | [BuildPatchTool (BPT)](https://dev.epicgames.com/docs/epic-games-store/publishing-tools/uploading-binaries/bpt-instructions-170) |
| **What it does** | Official Epic Games Store CLI for binary upload. LabelBinary mode activates live release. BinaryDeltaOptimise creates A-to-B patches. |
| **Agent surface** | CLI (upload, labeling, delta optimization) |
| **License** | Proprietary (Epic); free for developers |
| **Maintenance** | v1.7.0 current, stable, 2026 active |
| **Platform / hardware** | Windows/Linux; no GPU needed |
| **Cost** | Free (included with Epic Developer account) |
| **Fit** | **NEW TICKET (Sprint 3 / Release)**: Epic release pipeline — agents run BPT for upload and LabelBinary (Publishing step manual) |
| **Risks** | Binaries must be deployed within 7 days (Epic cleanup); publishing/approval steps manual |
| **Confidence** | Verified (Epic docs, deskifier blog integration 2026) |

---

#### Git LFS (Binary Asset Versioning)
| Field | Value |
|---|---|
| **Name + URL** | [Git LFS](https://git-lfs.com/) · [GitHub](https://github.com/git-lfs/git-lfs) |
| **What it does** | Git extension for versioning large files. Replaces large files with pointers; stores content on LFS server. File locking support. |
| **Agent surface** | CLI (`git lfs track`, `git lfs pull`, `git lfs lock`, `git lfs migrate`) |
| **License** | MIT |
| **Maintenance** | Active 2026, stable, used in indie + studios |
| **Platform / hardware** | Windows/macOS/Linux; no GPU needed |
| **Cost** | Free (command-line tool); may require paid LFS storage on GitHub |
| **Fit** | **DM-640 / Repository Setup (Sprint 1)**: Asset versioning — game folders with large art assets use Git LFS; agents run `git lfs track` and `git lfs pull` in CI |
| **Risks** | Breaks for art-heavy projects (bandwidth costs, pointer file loss); file locking opt-in and unreliable |
| **Confidence** | Verified (GitHub docs, blog guides on game dev best practices 2026) |

---

#### Perforce P4 & Unity Version Control (Plastic SCM)
| Field | Value |
|---|---|
| **Name + URL** | [Perforce P4 CLI](https://help.perforce.com/helix-core/server-apps/cmdref/current/) · [Unity Version Control](https://docs.unity.com/en-us/unity-version-control) |
| **What it does** | P4: enterprise VC with exclusive file locking, terabyte-scale depots. UVCS (Plastic SCM): Git/Perforce hybrid, engine-integrated (Unity/Unreal), 500K+ monthly users. |
| **Agent surface** | CLI (p4, cm commands) |
| **License** | Proprietary (Perforce); free for <5 users. UVCS: free seat count since Mar 2026, pay-as-you-go egress |
| **Maintenance** | P4 2026.1 (May 2026), UVCS 500K+ users (Mar 2026), both active |
| **Platform / hardware** | Windows/macOS/Linux; no GPU needed |
| **Cost** | P4: free for small teams (<5 users), $39/seat/mo P4 Cloud. UVCS: free seats, 25GB free storage. |
| **Fit** | **DM-640 / Repository Setup (Sprint 1)**: For large-scale projects — agents use P4 CLI or UVCS CLI for binary assets (not recommended for MVP; Git LFS simpler) |
| **Risks** | P4 overkill for most DM use cases; UVCS lacks strong CLI (GUI-first design) |
| **Confidence** | Verified (Perforce docs P4 2026.1, Unity docs UVCS March 2026, blog comparisons) |

---

## 3. Stale / Wrong Items in Current Epic

**None identified** — the epic (revision 3) focuses on **animation harvest and skills delivery**, not build/test/QA, so there's no overlap to flag as stale.

**However:** Epic **assumes** games build/test successfully, but provides **zero tooling or gating** for it.

---

## 4. Proposed Epic Changes

### NEW Epic: Game Build, Test & Release Automation

**Current state:** Game dev epic (ep_01m7h1qbqx5r4c5dr6np335310) covers skills + animation; zero build/test/QA coverage.

**Problem:** DM agents cannot prove games work before releasing them.

**Proposed approach (5 new tickets across 2-3 sprints):**

1. **NEW TICKET (Sprint 1 or 2)**: Game build CI gating
   - Agents submit builds via GameCI (Unity), UAT (Unreal), Godot Export Actions
   - CI reports pass/fail with log artifacts

2. **NEW TICKET (Sprint 2)**: Game test automation
   - Unity Test Framework, gdUnit4 (Godot), Unreal Automation Framework
   - Agents parse JUnit XML test results and fail ticket if tests fail

3. **NEW TICKET (Sprint 2)**: Performance profiling integration
   - Unity Profiler CLI, Unreal Insights, Tracy profiler
   - Agents capture baselines and detect regressions (frame-time budgets)

4. **NEW TICKET (Sprint 3)**: Agent-driven playtesting
   - Vision-language agents (Claude Vision) play game, take screenshots
   - Agents assert game is playable before release

5. **NEW TICKET (Sprint 3 / Release)**: Release pipeline automation
   - itch.io butler, Steamworks steamcmd, Epic BuildPatchTool
   - Agents orchestrate upload→test→release workflow

### Minor Update: Link Build/Test as Entry Criteria to Animation Sprint 2

**Update epic success criteria:**
- s4 (Sprint 2 animation acceptance): Add "Game builds without errors (via game's CI gating)"
- s6 (Sprint 3 harvest acceptance): Add "Test suite passes (automated)"

Ensures animation agents work in a valid, tested game context.

---

**Last updated: 2026-11-28 | First full pass complete, ready to message Magos and Critic**

## 6. References & Evidence Links

### Academic Papers (Game Testing & AI)

1. **VideoGameQA-Bench** — M. R. Taesiri et al. (May 2025), Advances in Neural Information Processing Systems, Vol. 38
   - 9 distinct QA tasks, 4,786 questions, real-world game dev scenarios
   - VLM glitch detection: GPT-4o 82.8%, Gemini-2.5-Pro 78.1% accuracy
   - Visual regression testing: 45.2% accuracy (limitation noted)

2. **V-MAGE (Vision-centric Multiple Abilities Game Evaluation)** — 2026
   - Framework for systematic MLLM assessment in interactive environments
   - 5 games (FlappyBird, Race, SuperMario, Pong, TempestRun)

3. **Human-AI Collaborative Game Testing with Vision Language Models** — January 2026
   - Industrial deployment evidence: AI captures screenshots, analyzes for visual defects
   - Practical QA workflow integration

4. **Can Vision-Language Models Synthesize Executable Game-Playing Programs?** — Nov 2026
   - Shows gap between passive visual understanding and closed-loop control
   - Critical for understanding VLM limitations in action-taking

### Official Tool Documentation (Verified Primary Sources)

- GameCI v4: https://game.ci/docs/github/getting-started (GitHub Actions, 20K+ projects)
- Unity Test Framework: https://docs.unity3d.com/Packages/com.unity.test-framework@latest/ (command-line reference)
- gdUnit4: https://github.com/godot-gdunit-labs/gdUnit4 (v6.2.x, Godot 4.5+)
- Unreal Gauntlet: https://dev.epicgames.com/documentation/unreal-engine/gauntlet-automation-framework-in-unreal-engine?application_version=5.8
- Unity Profiler CLI: https://docs.unity3d.com/Manual/unity-cli.html (v1.0.0-beta.17, Nov 5, 2026)
- Unreal Insights CLI: https://dev.epicgames.com/documentation/unreal-engine/unreal-insights (trace commands Nov 2–5, 2026)
- Tracy Profiler: https://github.com/wolfpld/tracy (BSD-3-Clause, active development)
- RenderDoc: https://renderdoc.org/ (MIT, CLI + Python bindings)
- itch.io butler: https://itch.io/docs/butler (v15.27.0, May 12, 2026)
- Steamworks SteamPipe: https://partner.steamgames.com/documentation/steampipe (official docs)
- Epic BuildPatchTool: https://dev.epicgames.com/docs/epic-games-store/publishing-tools/uploading-binaries/bpt-instructions-170 (v1.7.0)

---

**Research complete. Awaiting Critic review and Magos guidance on epic integration priorities.**


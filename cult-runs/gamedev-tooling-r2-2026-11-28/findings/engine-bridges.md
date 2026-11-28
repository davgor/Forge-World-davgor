# Engine bridges: agent-drivable engine/editor integration and gamedev skill packs

Acolyte Engine Bridges (stand-in research slot), run 2, 2026-11-28.
Scope: how an agent started by Dark Mechanicus (DM) reaches a game engine (MCP, CLI, headless, HTTP, editor scripting) across all engines, which skill packs to ship, and what the Sprint 1 detector should recognise.

Method and limits:
- Every `verified` entry was opened this session (URL given). The unauthenticated GitHub API quota (60/h, shared on this machine) ran out after the first pack checks. Later repo stats come from the public github.com repo pages: the embedded `stargazerCount`/`spdxId` JSON, `/releases/latest` and `/commits`. npm and crates.io stats come from their registry APIs.
- Leads from `../gamedev-tooling-2026-11-28/findings/engine-bridges.md` were re-checked, not copied. Several are wrong; see §2.9.

---

## 1. Top picks (ranked)

| # | Pick | Verdict | Epic ticket it changes |
|---|------|---------|------------------------|
| 1 | **Unreal MCP** (`ModelContextProtocol` + `AllToolsets` plugins, UE 5.8, experimental) | **ADOPT** (keep it, but fix the setup) | DM-645 Q6, DM-649, DM-646 (HTTP `mcpServer` spec) |
| 2 | **Unity CLI 1.1.0 + `com.unity.pipeline` 1.0** (`unity command` / `unity eval`, plus `unity mcp` as the MCP mode) | **ADOPT** (keep it, but fix the setup) | DM-645 Q7, DM-649, DM-647 (install source) |
| 3 | **Vendor-official engine skills**: Epic `unreal-engine-skills-for-claude-code-plugin` (MIT) and Unity `skills` / `unity-agent-plugin` (Unity Companion License) | **TRIAL** (Epic skill: ADOPT-able now; Unity skills: license check first) | NEW ticket A (Sprint 1 or 2); DM-640 guidance text |
| 4 | **`gamedev-skills/awesome-gamedev-agent-skills` v2.0.0 @ `2ee8518…`** | **ADOPT** (pin is correct) | DM-639 unchanged; DM-640 detector gaps (pick 6) |
| 5 | **Official connections for the other engines**: Roblox Studio built-in MCP; Godot headless CLI + GDScript LSP/DAP; Bevy Remote Protocol; Defold editor HTTP API (OpenAPI); GameMaker `gm-cli resourcetool mcp`; PlayCanvas `editor-mcp-server` | **TRIAL** (Roblox: ADOPT) | NEW ticket B (Sprint 2 optional, or a Sprint 4) |
| 6 | **Detector additions** (GameMaker `*.yyp`, Babylon/PlayCanvas deps, Unreal source-build `EngineAssociation`, Godot feature tag) and a per-engine "connection available" hint | **ADOPT** | DM-640 (scope addition), DM-643 card text |
| 7 | Community live-editor MCPs: `hi-godot/godot-ai`, `natepiano/bevy_brp` (`bevy_brp_mcp`) | **TRIAL**, opt-in community capability, only where no official live bridge exists | NEW ticket B (optional rows) |
| 8 | Third-party Unity MCPs (`CoplayDev/unity-mcp`, `IvanMurzak/Unity-MCP`) | **REJECT** for the epic (the official CLI covers this; the person's non-goal stands) | none |
| 9 | Phaser Game Agent MCP (`@phaser-ae/cli`, cloud sandbox, paid per minute) | **REJECT** (cloud, credits, account) | none |
| 10 | Babylon `@babylonjs/mcp-servers`, O3DE PythonEditorBindings / `o3de-mcp`, `Coding-Solo/godot-mcp` | **WATCH** | none |

### Pick 1: Unreal MCP (ADOPT, with corrections)
Epic's own doc (5.8, Experimental) describes an MCP server inside the editor process:
- **Transport:** Streamable HTTP/SSE only, at `http://127.0.0.1:8000/mcp`. stdio and WebSocket are not supported.
- **Plugins:** it needs the **All Toolsets** plugin (the server exposes no tools without it) plus Toolset Registry (enabled automatically).
- **Auto-start:** an **Editor Preference** (per user, default `false`). The `-ModelContextProtocolStartServer` / `-ModelContextProtocolPort=N` command-line flags start it regardless.
- **Client config:** `GenerateClientConfig` writes `.mcp.json` into the project root. For Codex it writes a TOML file once and never overwrites it.
- **Tool search** is on by default, so clients see only the meta-tools `list_toolsets`, `describe_toolset` and `call_tool`.
- **Security:** no authentication and loopback only. Analytics are on by default (`ModelContextProtocol.EnableAnalytics`).

DM-649 must change as follows:
- (a) The confirmed `.uproject` edit enables **both** `ModelContextProtocol` and `AllToolsets`.
- (b) DM starts the server through the launch flag with a **per-project port** and does not touch the person's Editor Preferences.
- (c) The capability's `mcpServer` spec must support `{ type: "http", url }`. The current DM-646 spec is `command, args, env` (stdio only). OMP's MCP config supports Streamable HTTP (omp docs `mcp-config.md`).
- (d) DM writes its own per-chat overlay and must never run `GenerateClientConfig`, because it writes into the repository (non-goal).
- (e) Pair it with Epic's `unreal-mcp` skill (pick 3), which teaches the tool-search contract.

New tests are sketched in §1 (NEW ticket C). The UE 5.9 Preview docs already enable Unreal MCP by default and add agent skills and Resources, so this route is the long-term one.

### Pick 2: Unity CLI + Pipeline package (ADOPT, with corrections)
The epic's claim holds: Unity deprecated the in-Editor MCP server in `com.unity.ai.assistant`, and the Unity CLI replaces it. Today's details the epic lacks:
- **MCP stays supported, through the CLI.** `unity mcp` / `unity mcp configure <client>` is "fully supported". `unity command` and `unity eval` drive the Editor directly and are "faster and use fewer tokens than MCP".
- **Unity account sign-in:** `unity pipeline install` is documented after `unity auth login`. That is a credential/consent step DM-649 does not mention.
- **Agent skills outside the repository:** `unity pipeline install` also installs the `unity-pipeline` agent skill for the running agent and for every client that already has a Unity skill (1.1.0 release notes). That writes into those clients' skill folders, outside DM's delivery model; DM-645 must probe and control it.
- **Install source is not npm:** an install script (`irm https://unity.com/install.ps1 | iex`), `winget install Unity.CLI` (MSIX), Homebrew cask or deb/rpm. The Unity Hub now installs the CLI automatically, so **detect an existing install first**.
- **Version limits:** `pipeline install` refuses Editors 6000.5.0 to 6000.5.2. Unity 6.3 is unaffected. The CLI sends a first-install analytics event.

### Pick 3: Vendor-official engine skills (TRIAL; NEW ticket A)
- **Epic:** `EpicGames/unreal-engine-skills-for-claude-code-plugin` is MIT, has 2,042 stars and its last commit was 2026-10-23. It holds one `unreal-mcp` skill and a bash SessionStart hook, and is published in Anthropic's official Claude plugin marketplace. Its security section names `ProgrammaticToolset.execute_tool_script` as arbitrary Python inside the editor.
- **Unity:** `Unity-Technologies/skills` has 1,334 stars and its last commit was 2026-11-24. It holds about 35 skills, among them `unity-cli` and `unity-pipeline`. `Unity-Technologies/unity-agent-plugin` (688 stars, v0.1.10-beta) ships a single `using-unity` router for Claude Code, Codex, Grok, Antigravity and Copilot. Both are under the **Unity Companion License** ("for Unity-dependent projects"), not OSI. Vendoring them into an app every user gets needs a licence decision.
- **Why it matters:** these are the engine vendors' own operating manuals for the exact bridges the epic adopts. The third-party pack (pick 4) teaches engine code, not how to drive Unreal MCP or the Unity CLI.

**NEW ticket A (Sprint 1, or first in Sprint 2): "Ship the engine vendors' bridge skills next to the gamedev pack".**
- **Scope:**
  - Extend the DM-639 sync script to a second pinned source: Epic's MIT repo at a commit, copying `skills/unreal-mcp/` only and not the bash hook.
  - For Unity, either (i) vendor `Unity-Technologies/skills` at a pinned commit after the Magos/person accepts the Companion License, or (ii) leave it out and let the Unity CLI install skills only after confirmation (decision recorded).
  - `gamedevGuidance` names the vendor skill path for the detected engine, beside the router.
  - THIRD_PARTY_NOTICES entries.
- **Tests:**
  1. startingCondition: fixture UE 5.8 folder, pack plus Epic skill vendored. action: `gamedevGuidance` for that folder. expectedResult: section names `router/SKILL.md` and `vendor-skills/unreal/unreal-mcp/SKILL.md`. verificationMethod: unit test.
  2. startingCondition: fixture Unity folder, Unity option (ii) chosen. action: build guidance. expectedResult: no Unity vendor path; text says the Unity CLI skill is installed through the connection setup. verificationMethod: unit test.
  3. startingCondition: sync script run with the Epic source and `--commit` of a different SHA. action: run. expectedResult: refuses and exits non-zero. verificationMethod: script unit test with injected fetch.
  4. startingCondition: packaged app. action: inspect resources. expectedResult: `SOURCE.json` lists both sources with commits, and the hook file is absent. verificationMethod: artifact inventory at Sprint 1 acceptance.

### Pick 4: awesome-gamedev-agent-skills pin (ADOPT; no change)
Checked through the GitHub API this session:
- Release `v2.0.0`, published 2026-11-11T14:00:52Z, target_commitish `2ee85183666929223cc8b1bdb53da5e7d3fb4804`.
- `git/ref/tags/v2.0.0` resolves to the same commit, dated 2026-11-11T14:00:49Z ("Merge pull request #52 … v2 quality pass for every skill").
- Licence Apache-2.0, 11,980 stars, not archived.
- `main` is 6 commits ahead, all README banner/sponsor docs, so there is no reason to re-pin.

Competing packs (secondhand, from search only): `Skyrant/gamedev-agent-skills` (74 skills), `minhhoit/gamedev-agent-skills` (73), `QOKIK/AI-Game-Skills` (92, Chinese), `poorvith-mp/skills-gamedev` (26), `abagames/agentic-gamedev-skills`. Several descriptions copy the pack's wording, which suggests forks or clones. None was opened; none is recommended.

### Pick 5: Official connections for the other engines (TRIAL; NEW ticket B)
Evidence on the epic's "official connections only" decision:
- **Defold** says it officially will not ship an MCP. It offers an editor HTTP API with `/openapi.json`, an Automation Bridge runtime extension and `bob` builds.
- **Godot:** no official MCP was found. Godot's official agent surfaces are the CLI (`--headless`, `--import`, `--export-release`, `--script`, `--check-only`, `--write-movie`) and `--lsp-port` / `--dap-port`.
- **Bevy's** official surface is BRP (`bevy_remote` 0.20.1). Its MCP adapter is a community crate.

So "official only" is workable for every engine if "official" means the **engine's own CLI/HTTP/RPC surface**, not necessarily an MCP. The person decided this for Unreal and Unity only. For other engines it is new ground, which the Magos should frame without reopening the Unreal/Unity decision.

**NEW ticket B (Sprint 2 optional, or a new Sprint 4 "Engine bridges beyond Unity/Unreal"): "Register official engine connections for Roblox, Godot, Bevy, Defold, GameMaker and PlayCanvas as per-folder capabilities".**
- **Scope, by engine:**
  - **Roblox:** register an `mcpServer` stdio spec. On Windows: `cmd.exe /c %LOCALAPPDATA%\Roblox\mcp.bat`. On macOS: `/Applications/RobloxStudio.app/Contents/MacOS/StudioMCP`. The person enables "Studio as MCP server" in Studio.
  - **Godot:** register a probe for the `godot` binary and a guidance block naming the headless commands (`--headless --import`, `--headless --check-only --script`, `--export-release`). Optionally add the LSP port.
  - **Bevy:** guidance on `RemotePlugin`, with an optional community `bevy_brp_mcp` (cargo install).
  - **Defold:** guidance naming the editor HTTP API and `/openapi.json`.
  - **GameMaker:** an npm capability `@gamemaker/gm-cli` with an `mcpServer` spec of `gm-cli resourcetool mcp`.
  - **PlayCanvas:** an npm capability `@playcanvas/editor-mcp-server`.
  - **All engines:** offer only the detected engine's row. Community MCPs are opt-in and labelled "community".
- **Tests:**
  1. startingCondition: fixture folder with `place.rbxlx`, Roblox capability enabled. action: start an OMP chat. expectedResult: the per-chat overlay holds `Roblox_Studio` with the platform's command. verificationMethod: overlay-writer unit test.
  2. startingCondition: fixture `project.godot` with `config/features=PackedStringArray("4.7", …)`. action: `get_project`. expectedResult: Godot 4.7 detected, and the card offers only the Godot connection. verificationMethod: component test.
  3. startingCondition: GameMaker fixture (`Game.yyp`), gm-cli capability enabled. action: start a chat. expectedResult: overlay holds `gm-cli resourcetool mcp`, pinned to the npm version. verificationMethod: unit test.
  4. startingCondition: Unity fixture folder. action: open the card. expectedResult: no Roblox/Godot/GameMaker rows. verificationMethod: component test.

### Pick 6: Detector additions (ADOPT; DM-640 scope addition)
The pack's `router/references/engine-detection.md` (read at the pinned commit) covers 12 engines: Godot, Unreal, Unity, Ebitengine, Bevy, Phaser, PixiJS, three.js, Defold, LÖVE, pygame and Roblox.

Proposed additions:
- **GameMaker:** a `*.yyp` root file (secondhand: the gm-cli README runs its commands "in a folder with a `.yyp` file").
- **Babylon.js:** `@babylonjs/core` / `babylonjs` dependency, at low confidence like three.js. The package names are secondhand.
- **PlayCanvas:** `playcanvas` dependency, low confidence (secondhand).
- **Unreal:** `EngineAssociation` can be empty or a GUID in source builds [INFERENCE from common UE practice, unverified this session]. Show "Unreal (source build)" rather than a bogus version.
- **Godot:** parse the version from `config/features` (the pack says so).
- **Connection hint:** the card shows "connection available" per engine (Unreal MCP, Unity CLI, Roblox MCP, …).

**NEW ticket C (folds into DM-649): tests for the Unreal MCP correction.**
1. startingCondition: `.uproject` fixture without plugins. action: apply the Unreal MCP setup. expectedResult: both `ModelContextProtocol` and `AllToolsets` entries added once, other JSON byte-identical, revert restores bytes. verificationMethod: unit test.
2. startingCondition: Unreal capability enabled, project port 8123. action: "Open Unreal for agents". expectedResult: editor argv contains `-ModelContextProtocolStartServer -ModelContextProtocolPort=8123`, and no Editor Preference file is written. verificationMethod: launch-spec unit test.
3. startingCondition: OMP chat in that folder. action: build the overlay. expectedResult: `{ "type": "http", "url": "http://127.0.0.1:8123/mcp" }`, and no `.mcp.json` in the repository. verificationMethod: unit test plus `/mcp list` capture on the GPU machine.

---

## 2. Stale or wrong items in the current epic

1. **DM-649 / DM-645 Q6, Unreal MCP setup is incomplete.** "adds the plugin to the `.uproject` Plugins array … declares the `mcpServer` spec" leaves out three things: the **All Toolsets** plugin, without which the server exposes no tools; that auto-start is a per-user Editor Preference (default false), so DM should use the `-ModelContextProtocolStartServer` launch flag; and that the transport is HTTP/SSE only. Evidence: https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor?application_version=5.8&lang=en-US (Setup, Configuration Reference, Limitations).
2. **DM-646, the `mcpServer` spec (command, args, env) cannot describe Unreal MCP.** Unreal MCP is a URL, not a process. The spec needs an HTTP variant, and the default port 8000 needs a per-project override (`-ModelContextProtocolPort=N`). Same evidence.
3. **Repo-write risk not covered by the non-goal.** `ModelContextProtocol.GenerateClientConfig` writes `.mcp.json` (and a write-once Codex TOML) to the project root. The epic's setup must never use it. Same evidence.
4. **DM-649 / DM-645 Q7, the Unity Pipeline setup needs `unity auth login`** (a Unity account sign-in), which the epic does not list as a consent/credential step. `unity pipeline install` also installs a `unity-pipeline` agent skill into agent clients' skill folders. Evidence: https://docs.unity.com/en-us/unity-cli/unity-pipeline/unity-pipeline-package (last updated 2026-11-27) and https://docs.unity.com/en-us/unity-cli/release-notes/2026/november (1.1.0, 2026-11-25).
5. **The wording "Unity deprecated its in-Editor MCP in favour of the Unity CLI + Pipeline package" is half the story.** The CLI has its own MCP mode (`unity mcp`, "fully supported"), so DM can offer Unity over MCP too. Unity recommends `unity command` / `unity eval` for shell-capable agents. Evidence: https://docs.unity.com/en-us/unity-cli/replace-mcp-server-unity-cli (last updated 2026-11-06).
6. **Risks line "Unity CLI is new" / DM-647 install sources.** The CLI is at 1.1.0 (GA, 2026-11-25) and installs via script, winget (MSIX), Homebrew cask or deb/rpm, not npm. The Unity Hub installs it automatically, so detect it before installing. The Capabilities installer needs a winget/MSIX or "detect-only" source for it. Evidence: https://docs.unity.com/en-us/unity-cli/use-unity-cli (last updated 2026-11-27).
7. **The non-goal "Third-party Unity MCP plugins (openclaw)" names something not found.** The actual third-party Unity MCPs are `CoplayDev/unity-mcp` (16,259 stars, v10.3.0) and `IvanMurzak/Unity-MCP` (4,716 stars, 1.16.0). The non-goal stands; fix the example name. "openclaw" is `unverified`.
8. **Not stale, but forward-moving:** the UE 5.9 Preview docs say "Unreal MCP is enabled by default" and add agent skills and Resources to the MCP server. As far as was checked, 5.8 is still the latest non-preview release (5.9 Preview 2 announced on the forums). Keep the 5.8 pin and note that 5.9 removes the plugin-enable step. Evidence: https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor?lang=en-US (5.9 page), https://forums.unrealengine.com/t/preview-2-unreal-engine-5-9-preview/2852840 (search result only, `secondhand`).
9. **The prior run's engine-bridges file is wrong in places:**
   - "Phaser Game Agent MCP … MIT, free" is wrong: it is a paid cloud agent ("From $0.01 per minute").
   - "Unity CLI … License Proprietary (bundled with Unity 6.3+)" is wrong: the CLI is a separate free binary.
   - "Unreal MCP … stdio" is wrong: it is HTTP/SSE only.
   - "o3de-mcp Apache-2.0": GitHub shows NOASSERTION.
   - "REA 200K+ stars" and "mcp-for-blender 26K stars" do not match: the blender repo shows 36,143 stars. REA was not checked (Sprint 3, other slot).
10. **Pack pin, no fault found:** v2.0.0 → `2ee85183666929223cc8b1bdb53da5e7d3fb4804` is correct as of today (API, above).

---

## 3. Evidence table (per tool)

### 3.1 Unreal MCP (`ModelContextProtocol`), Epic, UE 5.8
- URL: https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor?application_version=5.8&lang=en-US
- What: MCP server inside the editor process. Tools come from the Toolset Registry (Python or C++ toolsets).
- Agent surface: MCP over Streamable HTTP/SSE at `127.0.0.1:8000/mcp`. Console: `ModelContextProtocol.StartServer|StopServer|RefreshTools|GenerateClientConfig`. Flags: `-ModelContextProtocolStartServer`, `-ModelContextProtocolPort=N`.
- License: bundled with the engine (Unreal EULA). Telemetry: `ModelContextProtocol.EnableAnalytics` defaults to true.
- Maintenance: Experimental in 5.8. The 5.9 Preview docs extend it.
- Platform: wherever the editor runs. No separate VRAM need.
- Cost: free with UE.
- Fit: DM-649, DM-646, DM-645 Q6, s4/s5.
- Risks: no authentication, and any local process can call it. `execute_tool_script` runs arbitrary Python (Epic plugin README). Calls must not overlap (game-thread serial). Live Coding cannot add tools.
- Confidence: verified.

### 3.2 Unreal Python editor scripting / commandlets / Remote Control API, Epic
- URLs: https://dev.epicgames.com/documentation/unreal-engine/scripting-the-unreal-editor-using-python?application_version=5.8 and https://dev.epicgames.com/documentation/unreal-engine/remote-control-api-http-reference-for-unreal-engine?lang=en-US
- What:
  - Python in the editor (Experimental): `UnrealEditor-Cmd.exe <uproject> -ExecutePythonScript=<file>`, or headless `-run=pythonscript -script=<file|code>`.
  - Remote Control API (Beta): HTTP `PUT /remote/object/call`, `/remote/batch`, `GET /remote/info`, plus WebSocket.
- Agent surface: headless CLI plus HTTP.
- License: Unreal EULA. Maintenance: current 5.8/5.9 docs.
- Fit: the headless fallback when the editor is not running. Batch FBX import in CI (shared with Build QA's scope). It is not a replacement for Unreal MCP.
- Risks: arbitrary code. Remote Control's ports and settings were not read in full; the port 30010 from the prior run is `unverified`. RunUAT/UBT were not opened this session (left to Build QA).
- Confidence: verified for Python and Remote Control HTTP.

### 3.3 Epic `unreal-engine-skills-for-claude-code-plugin`
- URL: https://github.com/EpicGames/unreal-engine-skills-for-claude-code-plugin
- What: the `unreal-mcp` skill (tool-search contract, setup, optional `unreal_mcp_proxy` for editor restarts, `create-toolset` skill) and a bash SessionStart hook.
- Agent surface: skill (SKILL.md) plus Claude plugin.
- License: MIT. Maintenance: 2,042 stars, 54 commits, last commit 2026-10-23. Published in `claude-plugins-official`.
- Platform: the hook needs bash (Git Bash/WSL on Windows). The skill itself is plain Markdown.
- Cost: free.
- Fit: NEW ticket A. It gives Artis and every Unreal chat a vendor-written MCP operating manual.
- Risks: its own security section warns about broad editor access and `--dangerously-skip-permissions`.
- Confidence: verified.

### 3.4 Unity CLI (`unity`), Unity
- URLs: https://docs.unity.com/en-us/unity-cli/use-unity-cli, https://docs.unity.com/en-us/unity-cli/release-notes/2026/november, https://docs.unity.com/en-us/unity-cli/replace-mcp-server-unity-cli
- What: a standalone binary. It installs and manages Editors and modules, creates and opens projects, runs headless builds and tests, drives a running Editor (`unity command`, `unity eval`, `unity recompile`), runs an MCP mode (`unity mcp`, `unity mcp configure <client>`), installs skills (`unity skill install|show|uninstall|sync`) and scaffolds CI (`unity ci init`).
- Agent surface: CLI with `--format json|ndjson|tsv` and stable exit codes, plus MCP.
- License: free and separate from Unity AI (the replace-MCP page). Exact EULA text not opened (`unverified`). Analytics: a first-install event (1.1.0 notes). Hint opt-out via `UNITY_NO_AGENT_HINTS`.
- Maintenance: 1.1.0 on 2026-11-25. The October 2026 notes exist.
- Platform: Windows 10 21H1+, macOS 14+, Linux with glibc ≥ 2.31.
- Cost: free. `unity auth login` is needed for the Pipeline install.
- Fit: DM-649, DM-645 Q7, DM-647 install sources.
- Risks: `irm | iex` install script, so prefer winget/MSIX or detect the Hub-installed copy. Writes agent skills outside DM's control. Account sign-in.
- Confidence: verified.

### 3.5 Unity Pipeline package (`com.unity.pipeline`)
- URL: https://docs.unity.com/en-us/unity-cli/unity-pipeline/unity-pipeline-package (package docs index https://docs.unity3d.com/Packages/com.unity.pipeline@latest shows `@1.0`)
- What: an Editor package exposing a local HTTP API (localhost only) that the CLI uses. `unity pipeline install` edits `Packages/manifest.json`. `unity pipeline editors` verifies it (the screenshot caption shows port 7800).
- Agent surface: through the CLI (command, MCP).
- License: Unity package terms (not opened, `unverified`). Requires Unity 6.0+; refuses 6000.5.0 to 6000.5.2.
- Fit: DM-649 (as the epic says).
- Risks: the project-file edit is already gated by confirmation in the epic.
- Confidence: verified.

### 3.6 Unity official skills: `Unity-Technologies/skills` and `Unity-Technologies/unity-agent-plugin`
- URLs: https://github.com/Unity-Technologies/skills and https://github.com/Unity-Technologies/unity-agent-plugin
- What:
  - `skills`: about 35 vendor-maintained skills, including `unity-cli`, `unity-pipeline`, `new-unity-project`, `create-ui` and `migrate-birp-to-urp`. Installed with `npx skills add`.
  - `unity-agent-plugin`: a one-router plugin (`using-unity`) for Claude Code, Codex, Grok, Antigravity and Copilot.
- License: **Unity Companion License** ("for Unity-dependent projects"), read in `LICENSE.md` of both repos. Not OSI; vendoring scope needs review.
- Maintenance: skills has 1,334 stars and its last commit was 2026-11-24; the plugin has 688 stars, release v0.1.10-beta (2026-11-16) and its last commit was 2026-11-24. The repos do not accept PRs.
- Fit: NEW ticket A (option i/ii).
- Risks: licence scope. The plugin README warns the skills run C# in the open Editor.
- Confidence: verified.

### 3.7 gamedev-skills/awesome-gamedev-agent-skills
- URL: https://github.com/gamedev-skills/awesome-gamedev-agent-skills (API checks listed in pick 4)
- What: 79 skills plus a router, with a 12-engine detection table.
- Agent surface: skills.
- License: Apache-2.0. Maintenance: v2.0.0 (2026-11-11), 11,980 stars, repo created 2026-06-24.
- Fit: DM-639/DM-640 as planned.
- Risks: third-party text, already mitigated by the epic.
- Confidence: verified.

### 3.8 Roblox Studio built-in MCP server
- URL: https://create.roblox.com/docs/studio/mcp (last updated 2026-11-24). Plugin repo: https://github.com/Roblox/roblox-studio-agent-plugin (MIT, 50 stars, last commit 2026-11-09).
- What: an MCP server built into Studio. Tools include script read/edit, `execute_luau`, playtest start/stop, input simulation, `screen_capture` (with video), `save_place`, `generate_mesh` / `generate_animation` / `generate_avatar`, and a `studio_id` on every call for multiple instances.
- Agent surface: MCP over stdio. Windows: `cmd.exe /c %LOCALAPPDATA%\Roblox\mcp.bat`; macOS: `…/RobloxStudio.app/Contents/MacOS/StudioMCP`.
- License: Roblox terms (Studio). Plugin MIT.
- Platform: Windows and macOS.
- Cost: free. The AI generation tools are Roblox-hosted; their quotas were not checked.
- Fit: NEW ticket B. It is official, so it matches the epic's policy.
- Risks: `execute_luau`. `submit_feedback` sends reports to Roblox (the doc says no source or PII).
- Confidence: verified.

### 3.9 Godot editor CLI, LSP and DAP (official)
- URL: https://docs.godotengine.org/en/stable/tutorials/editor/command_line_tutorial.html. Stable version 4.7.2 per https://godotengine.org/download/windows/
- What: `--headless`, `-e/--editor`, `--import`, `--export-release <preset> <path>`, `--script`, `--check-only`, `--write-movie`, `--lsp-port`, `--dap-port`, `--debug-server`.
- Agent surface: CLI/headless, GDScript LSP and DAP.
- License: MIT (engine). Platform: all three OSes. Cost: free.
- Fit: NEW ticket B (guidance plus a binary probe). The epic currently has no Godot connection at all.
- Risks: low.
- Confidence: verified.

### 3.10 `hi-godot/godot-ai` (community)
- URL: https://github.com/hi-godot/godot-ai
- What: a Godot editor addon plus a Python MCP server run by uv. It has "46 tools and 120+ operations" (README) and needs Godot 4.7+.
- Agent surface: MCP (stdio via `godot-ai attach`).
- License: MIT. Maintenance: 3,740 stars, v4.4.2 (2026-11-16), last commit 2026-11-23.
- Fit: optional community row in NEW ticket B. It fits the uv-tool installer the epic already adds.
- Risks: **anonymous telemetry on by default** (opt out with `GODOT_AI_DISABLE_TELEMETRY=true`). "Configure" defaults to *global* client scope and can modify a checked-in `.mcp.json`, so DM must write its own overlay instead.
- Confidence: verified.

### 3.11 `Coding-Solo/godot-mcp` (community)
- URL: https://github.com/Coding-Solo/godot-mcp
- What: launch the editor, run projects, capture debug output.
- License: MIT. Maintenance: 6,804 stars, **last commit 2026-04-16** (7 months idle).
- Verdict: WATCH.
- Confidence: verified.

### 3.12 Bevy Remote Protocol (`bevy_remote`) and `bevy_brp_mcp`
- URLs: https://crates.io/crates/bevy_remote (0.20.1, the same as `bevy` 0.20.1, updated 2026-10-28) and https://github.com/natepiano/bevy_brp (mcp/README)
- What: BRP is Bevy's official JSON-RPC for a running app (entities, components, resources). `bevy_brp_mcp` (MIT OR Apache-2.0, 0.23.0 for Bevy 0.20, 2026-10-09) adds launch/build/log tools, and `bevy_brp_extras` adds screenshots and input.
- Agent surface: BRP over HTTP; MCP over stdio (cargo install).
- Maintenance: 82 stars, last commit 2026-11-17.
- Fit: NEW ticket B (official BRP guidance plus optional community MCP).
- Risks: the game must add `RemotePlugin` (a code change in the person's game). Compiling with cargo is slow on the first run.
- Confidence: verified.

### 3.13 Defold editor HTTP API, Automation Bridge and bob (official), plus community MCPs
- URL: https://defold.com/manuals/ai-agents/
- What: the editor exposes a local HTTP API with `/openapi.json` (commands, build results, console, `/ref`, previews, `/eval`). The official Automation Bridge extension covers a running game. `bob` handles CLI builds. Defold explicitly ships no official MCP. Community MCPs: `Fulviuus/defold-mcp` (MIT, 21 stars, last commit 2026-06-30) and ChadAragorn's.
- Agent surface: HTTP (OpenAPI) and CLI.
- License: Defold licence (GitHub shows NOASSERTION; text not read, `unverified`).
- Fit: NEW ticket B (guidance only).
- Risks: `/eval` is privileged; Defold's own doc recommends privilege tiers.
- Confidence: verified (manual).

### 3.14 GameMaker `@gamemaker/gm-cli` (official)
- URLs: https://www.npmjs.com/package/@gamemaker/gm-cli (registry: 2.4.1, Apache-2.0, modified 2026-09-28) and https://github.com/YoYoGames/gm-cli (Apache-2.0, 52 stars, last commit 2026-11-11)
- What: `init`, `compile`, `run` and `package` (it downloads the runtime itself), plus `resourcetool` to edit projects without the IDE, with `gm-cli resourcetool mcp` as an MCP server. `manual` search. Guest licence by default.
- Agent surface: CLI and MCP (stdio).
- Fit: NEW ticket B. npm-first, so it fits the Capabilities installer directly.
- Risks: the downloaded runtime toolchain is a supply-chain surface.
- Confidence: verified (npm registry readme plus GitHub page).

### 3.15 PlayCanvas `@playcanvas/editor-mcp-server` (official)
- URL: https://github.com/playcanvas/editor-mcp-server (MIT, 153 stars, last commit 2026-11-11; npm 0.7.1, 2026-09-09)
- What: an MCP server that the browser PlayCanvas Editor connects to (port 52000). README badge: "~43k tokens of tool definitions".
- Agent surface: MCP (npx). Needs Node 22.18+ and a Chrome permission.
- Cost: the PlayCanvas Editor is a hosted service; plan limits not checked.
- Fit: NEW ticket B (npm). Its token cost is high, so only enable it per folder.
- Confidence: verified.

### 3.16 Babylon.js `@babylonjs/mcp-servers` (official)
- URL: https://doc.babylonjs.com/toolsAndResources/mcpServers (npm 9.38.0, Apache-2.0, modified 2026-11-26)
- What: MCP servers for Babylon's *node editors* (Node Material, Node Geometry, Node Render Graph, Node Particle): create, validate, import, export and live-sync graphs. It is not a scene/game-runtime bridge.
- Verdict: WATCH (narrow).
- Confidence: verified.

### 3.17 Phaser Game Agent MCP
- URLs: https://phaser.io/agent/mcp/manual and https://phaser.io/news/2026/07/phaser-game-agent-mcp-setup
- What: connects agents to Phaser's hosted Game Agent. Setup runs `npx -y @phaser-ae/cli setup`, signs in to phaser.io and installs a skill. Pricing: "From $0.01 per minute". The repo `phaserjs/phaser-game-agent` is MIT with 10 stars and its last commit was 2026-07-01.
- Verdict: REJECT (cloud, credits, account). For Phaser, three.js and PixiJS projects the useful surface is a dev server plus browser automation (Build QA's scope).
- Confidence: verified.

### 3.18 O3DE PythonEditorBindings (official) and `nickschuetz/o3de-mcp`
- URLs: https://docs.o3de.org/docs/user-guide/editor/editor-automation/ and https://github.com/nickschuetz/o3de-mcp (21 stars, licence NOASSERTION on GitHub, last commit 2026-10-09)
- What: the official Python editor bindings gem (REPL or a script at launch). A community MCP plus a companion gem.
- Verdict: WATCH (low adoption). The detection signal is not in the pack.
- Confidence: verified.

### 3.19 Third-party Unity MCPs (for the record)
- `CoplayDev/unity-mcp`: MIT, 16,259 stars, v10.3.0 (2026-10-04), last commit 2026-11-17.
- `IvanMurzak/Unity-MCP`: Apache-2.0, 4,716 stars, 1.16.0 (2026-11-28).
- Both are verified (github.com pages). REJECT for the epic (the person's non-goal; the official CLI now covers MCP).

---

## 4. Leads not verified (do not cite without opening)

- RunUAT/UnrealBuildTool command lines and commandlet list (left to Build QA).
- Remote Control default ports (30010 HTTP / 30020 WS from search snippets).
- Unreal `EngineAssociation` GUID behaviour for source builds.
- Unity CLI EULA text.
- Whether `unity pipeline install` can skip the agent-skill install (no flag seen in the docs read).
- The exact `.uplugin` name of "All Toolsets": the Epic plugin README says `AllToolsets`; it was not seen in a `.uproject` example.
- GameMaker `*.yyp` as a detection signal (the gm-cli README implies it).
- Babylon/PlayCanvas npm dependency names as detection signals.
- Roblox generation-tool quotas.
- Godot "no official MCP" (secondhand: https://fenbs.ai/blog/godot-mcp, plus searches found none).
- Competing skill packs: Skyrant, minhhoit, QOKIK, poorvith-mp, abagames (search snippets only).
- `estebanrfp/defold-ai`, `zrnge/defold-mcp`, `mehdivijeh/gamemaker-mcp` (macOS only per its description), `Ampersand-Game-Studios/gms-mcp` (PyPI 0.0.33 per snippet).
- "openclaw" (named in the epic's non-goals): not found.
- Stride / Flax / Cocos / MonoGame engine bridges: not researched.

# Integration proposal: game dev epic ep_01m7h1qbqx5r4c5dr6np335310, revision 4

Integrator (slot 5), run 2, 2026-11-28. Base: saved revision 3 (`../gamedev-tooling-2026-11-28/epic-digest.md`, DM-636..DM-660).
Inputs: `findings/{engine-bridges,build-qa-playtest,content-audio-2d,animation-ai,assets-3d}.md`, `review/factcheck.md` (Step 1 + Step 2), `review/critique.md` (see §0).

Citation keys: **[EB]** engine-bridges, **[BQ]** build-qa-playtest, **[CT]** content-audio-2d, **[AN]** animation-ai, **[A3]** assets-3d, **[FC1 #n]** factcheck Step 1 row n, **[FC1-S n]** Step 1 "stale or wrong" item n, **[FC2 #n]** factcheck Step 2 row n, **[CR]** critique. `§` numbers are the finding file's own section numbers.

Shape of the change (Magos guidance applied):
- Three sprints stay. No new sprint is added inside this epic (a Game QA sprint is offered only as a person decision, D6).
- Sprint 1 absorbs: detector additions, per-engine "official agent surface" text, and Epic's MIT `unreal-mcp` skill (NEW-1).
- Sprint 2 gets corrected pins and setup facts (Unreal MCP, Unity CLI, mcp-for-blender, Tripo CLI, Blender), an HTTP form of `mcpServer`, foot-lock cleanup, and one new ticket (NEW-2 asset gate).
- Sprint 3 gets corrected AssetRipper/CUE4Parse facts and named build entry points for quarantine.
- Audio/2D/narrative/localization go to the sibling epic outline (§g).
- Every rev-3 implementation ticket gets structured `testCases` (Magos addition).

---

## 0. Critic alignment and disagreements

`review/critique.md` did not exist when this draft was written. When it appears, this section records which items the critic marked ADOPT/TRIAL. Only those items stay, and only when factcheck has not marked them WRONG. Disagreements will be listed under "Disagreements" with evidence.

Factcheck WRONG items already applied in this draft:
- Unity CLI pin is **1.1.0** [FC2 #4, FC2 WRONG 1].
- tripo-cli requires **Node ≥22.12.0**, not 20 [FC2 #8].
- ACE-Step "<4 GB" holds only for the base model; XL needs ≥12 GB [FC2 #17]. This applies to the sibling epic only.

---

## (a) Title, intent/outcome, success criteria

### New title
`Game projects: auto-injected gamedev and engine-vendor skills, a Skitarii Artis 3D/animation agent, and animation harvest`
Reason: Sprint 1 now also ships Epic's official `unreal-mcp` skill (NEW-1) [EB pick 3, §3.3].

### Replacement outcome paragraphs (replace the `## Outcome` list items 1–3; keep the motivation sentence)

1. **Gamedev skills, auto-injected (Sprint 1).** The pinned third-party pack `gamedev-skills/awesome-gamedev-agent-skills` (v2.0.0, 79 Agent Skills plus a router, Apache-2.0) ships with the app. So does Epic's official MIT `unreal-mcp` skill at a pinned commit. When a folder's project files fingerprint a game engine, every agent the app starts there is told four things: the detected engine and its version, where the pack's router is, the engine vendor's skill when one is shipped, and that engine's official agent surface. Engines fingerprinted: Unreal `*.uproject`, Unity `Assets/` + `ProjectSettings/ProjectVersion.txt`, Godot, Bevy, GameMaker, Phaser and the router's other signals. Official agent surfaces: Unreal MCP, Unity CLI, Godot headless CLI, Bevy Remote Protocol, Defold editor HTTP API, Roblox Studio MCP, GameMaker `gm-cli`. Recipients are hosted chats of every kind, Kanban card chats, and orchestrator-spawned workers and reviewers through execution packets. The folder page shows the detection and an Auto / On / Off override.
2. **Skitarii Artis (Sprint 2).** A specialised Skitarii (OMP) task agent for 3D modelling, rigging and animation. It drives Blender 5.2 through `mcp-for-blender` 2.3.4 (MCP first, telemetry and built-in third-party generators off). It sources props from Poly Haven and characters from Tripo through Tripo's official CLI (`tripo-cli`, MCP mode, per-chat cap enforced by an app-owned proxy). It rigs with Rigify + automatic weights; an optional learned auto-rig runs through WSL2 on the GPU machine. It retargets BVH/FBX mocap with a deterministic bpy pipeline and cleans clips: root motion, loop seams, foot contacts with foot-lock IK, and decimation. Before every export it verifies its own work with front / three-quarter / side renders. It passes every export through a glTF validation, budget and LOD gate. It then exports with the detected engine's preset and places assets through the official editor connections: Unreal MCP (HTTP, `ModelContextProtocol` + `AllToolsets`) and the Unity CLI 1.x with `com.unity.pipeline`. The toolchain is installed or detected and set up from the app after confirmation, as capabilities.
3. **Animation harvest and combat-timing reference (Sprint 3).** Unchanged in purpose. From games the person owns, Artis extracts animation clips: Unity through AssetRipper's local headless web/MCP server, Unreal through an app-owned CLI over the Apache-2.0 CUE4Parse library, proprietary formats through REA-assisted parsers. It retargets and cleans them and records combat frame-data JSON. All of it lives in a gitignored `reference_corpus/`. A quarantine check runs in Artis export/import and before the supported Unity (`unity build`) and Unreal (`RunUAT BuildCookRun`) game builds, and keeps corpus content out of shipped game content.

Sources: [EB pick 1–6], [A3 §1.1, §1.2, §1.3, §2.1], [AN §1.1], [FC1 #4–#8, #12, #14], [FC2 #1–#12], [BQ §2.5].

### Full replacement successCriteria
- **s1:** In a folder whose project files fingerprint a game engine (at least Unreal, Unity and Godot), every agent the app starts there receives three things: the detected engine and its version, the path of the pinned gamedev skills router, and that engine's official agent surface line. Agents covered: hosted chats of every kind, Kanban card chats, and workers and reviewers through their execution packet. In an Unreal folder the agents also receive the path of the vendored Epic `unreal-mcp` skill. In a non-game folder (this repository) no agent receives any of this.
- **s2:** The folder page shows the detected engine, version and signal, with an Auto / On / Off override. The override is stored in `.darkmechanicus/project.json` and applies on the next chat start or claim.
- **s3:** The pinned gamedev pack (v2.0.0, commit `2ee85183…4804`) and the pinned Epic `unreal-mcp` skill (MIT, without its bash hook) ship with the packaged app. Each comes with its LICENSE/NOTICE and a `THIRD_PARTY_NOTICES` entry, and both are reproducible with the sync script. Nothing is written into the person's repository to deliver them.
- **s4:** On the GPU machine, in a Unity 6.3 and an Unreal 5.8 project, the skitarii-artis agent produces a rigged, animated character through Blender MCP. The character uses a Tripo base or a person-approved CC0 base, a Rigify rig, and a retargeted clip cleaned with a foot-lock. Artis inspects a front / three-quarter / side render before export. The export passes the asset gate (glTF validation, budget, LOD or Nanite note), is made with the engine preset, and is imported through the official editor connection.
- **s5:** The following are installed (or detected when already present) and set up from the app after confirmation, as capabilities: Blender, uv, mcp-for-blender (telemetry off, built-in generators off), Tripo CLI (key, per-chat cap through an app-owned proxy), the Unreal MCP plugins (`ModelContextProtocol` + `AllToolsets`) and the Unity CLI with the Pipeline package. No setup step writes `.mcp.json` or other agent configuration into the person's repository.
- **s6:** Unchanged text from rev 3: "From a game the person owns, Artis extracts animation clips into a gitignored reference_corpus/ with a provenance manifest, retargets and cleans them, writes combat-timing JSON, and the quarantine check fails when a corpus-derived file lands under Assets/ or Content/. The supported Unity and Unreal game builds also stop before packaging and identify the path; clean fixtures build." Append: "The supported builds are `unity build` (Unity CLI) and `RunUAT BuildCookRun` (Unreal)."

Sources: s1 [EB pick 3, 5, 6], s3 [EB §3.3], s4 [A3 §1.3, §2.1 Poly Haven row], [AN §1.1], s5 [EB §2.1–2.6], [A3 §1.1–1.2], [FC2 #1–#9], s6 [BQ §2.5].

---

## (b) Per-ticket decisions for DM-636..DM-660

Text marked "Replace" is the exact new text. "Append" adds bullets at the end of the named section.

### DM-636 (Sprint 1 acceptance): AMEND
- **Replace c1 with:** "Inspect the Windows Electron Builder artifact from `npm run package:win` (or the matching published artifact). The actual app resources must contain:
  - `gamedev-skills/router/SKILL.md`, `skills/`, `LICENSE`, `NOTICE` and `SOURCE.json` naming v2.0.0 and its pinned commit;
  - `gamedev-vendor-skills/unreal/unreal-mcp/SKILL.md` with its MIT LICENSE, and `SOURCE.json` naming the Epic repository and pinned commit;
  - no `hooks/` folder from the Epic repository.

  Record artifact identity and resource inventory. `npm run build` alone is compile-only evidence."
- **Replace c2 with:** "`get_project` on these fixtures reports the engine, version and active:
  - a UE 5.8 folder (`Game/Fixture.uproject` with EngineAssociation 5.8);
  - a Unity folder (`Assets/` + `ProjectSettings/ProjectVersion.txt` 6000.3.x);
  - a Godot folder (`project.godot` with a 4.x feature tag).

  On this repository it reports no detection. `set_gamedev_skills` Off then Auto round-trips in project.json (command output in evidence)."
- **Append c7:** "In the packaged app, a chat started in the UE fixture has the Epic `unreal-mcp` skill path and the 'Unreal MCP' agent-surface line in its `## Video game project` section; a Unity fixture chat has the Unity CLI surface line and no Unreal skill path (file excerpts in evidence)."
- Sources: [EB pick 3, 6], NEW-1.

### DM-639 (vendor pack): AMEND (small)
- **Append to In scope:** "Make the sync script source-generic: `--source gamedev|unreal-vendor`. Each source has its own copy filter, destination folder and `SOURCE.json`. NEW-1 adds the second source. Refuse to run when the resolved commit differs from `--commit`."
- Keep c1–c4. Reason: NEW-1 reuses the script; one convention only [EB pick 3 test 3].
- Pin confirmed correct: v2.0.0 → `2ee85183666929223cc8b1bdb53da5e7d3fb4804`, still the latest release, 80 `SKILL.md` files (router + 79) [FC1 #1–#3], [EB pick 4].

```json
{"DM-639": [
 {"startingCondition": "A fixture upstream tree containing router/, skills/, LICENSE, NOTICE, README.md, .github/ and docs/; fetch injected (no network).", "action": "Run scripts/sync-gamedev-skills.mjs --source gamedev --tag v2.0.0 --commit 2ee85183666929223cc8b1bdb53da5e7d3fb4804 against the fixture.", "expectedResult": "Destination holds exactly router/, skills/, LICENSE, NOTICE and SOURCE.json; SOURCE.json has repository, tag v2.0.0, that commit and syncedAt.", "verificationMethod": "vitest/node test scripts/sync-gamedev-skills.test.mjs."},
 {"startingCondition": "Injected fetch resolves tag v2.0.0 to a different commit than the one passed with --commit.", "action": "Run the sync script.", "expectedResult": "Exits non-zero naming both commits; destination folder unchanged.", "verificationMethod": "Sync script unit test asserting exit code and untouched fixture folder."},
 {"startingCondition": "gamedevPackRoot inputs: packaged (resourcesPath set) and development (appPath only); SOURCE.json missing in one case and malformed in another.", "action": "Call gamedevPackRoot and readPackSource.", "expectedResult": "Packaged → <resources>/gamedev-skills; development → <appPath>/resources/gamedev-skills; readPackSource returns null for missing and malformed files.", "verificationMethod": "Unit test gamedevPack.test.ts."},
 {"startingCondition": "Vendored folder resources/gamedev-skills/ committed with .py and .go files.", "action": "Run npm run lint and npx vitest run.", "expectedResult": "Neither tool scans or reports files under resources/gamedev-skills/.", "verificationMethod": "Command output in evidence shows no paths under the vendored folder."}
]}
```

### DM-640 (detection, override, guidance text): AMEND (absorbs detection additions)
- **Append to In scope item 1 (Detection):**
  - "Additions beyond the upstream table: GameMaker `*.yyp` at the root (confidence `medium`); Babylon.js (`@babylonjs/core` or `babylonjs` dependency) and PlayCanvas (`playcanvas` dependency) at confidence `low`, like three.js.
  - Each addition must be confirmed on a fixture taken from the vendor's own template or docs before merge; drop any signal that cannot be confirmed.
  - Unreal `EngineAssociation` that is empty or not a dotted version (source builds) → version `null`, label 'Unreal (source build)'.
  - Godot version from `config/features` (e.g. `PackedStringArray("4.7", …)`).
  - Add `qa-evidence` to the skipped folders."
- **Append to In scope item 7 (Guidance text):**
  - "For the detected engine, add one **official agent surface** line from a static table in `src/core/gamedevGuidance.ts`:
    - Unreal: 'Unreal MCP (editor plugin, HTTP `127.0.0.1:<port>/mcp`) and editor Python';
    - Unity: 'Unity CLI (`unity command`, `unity eval`, `unity build`, `unity test`, `unity mcp`)';
    - Godot: 'godot CLI (`--headless --import`, `--check-only --script`, `--export-release`, `--write-movie`), GDScript LSP/DAP';
    - Bevy: 'Bevy Remote Protocol (`bevy_remote`, add `RemotePlugin`)';
    - Defold: 'editor HTTP API (`/openapi.json`) and `bob`';
    - Roblox: 'Roblox Studio built-in MCP server';
    - GameMaker: '`gm-cli` (`compile`, `run`, `resourcetool mcp`)';
    - others: none.
  - The line is guidance only; it installs nothing.
  - When a vendor skill is shipped for the engine (NEW-1), name its absolute path after the router."
- **Append to Tests:** "Detection fixtures for `.yyp`, `@babylonjs/core`, `playcanvas`, an empty `EngineAssociation` and a Godot feature tag; guidance includes the surface line for Unreal, Unity and Godot and none for pygame."
- Sources: [EB pick 5, pick 6, §3.9, §3.12, §3.13, §3.14, §3.8]. The GameMaker, Babylon and PlayCanvas signals are `secondhand` in [EB §4], so the confirm-or-drop rule applies.

```json
{"DM-640": [
 {"startingCondition": "Fake FsAdapter fixtures: Unity project in UnityProject/ subfolder with ProjectVersion.txt m_EditorVersion 6000.3.2f1; Unreal Game/Fixture.uproject with EngineAssociation \"5.8\"; Godot project.godot with config/features PackedStringArray(\"4.7\"); a .csproj next to project.godot.", "action": "Call detectGameEngine on each root.", "expectedResult": "Unity 6000.3.2f1 (signal UnityProject/), Unreal 5.8, Godot 4.7 (Godot wins over .csproj); read log shows no reads under Library, Content, Assets, Intermediate, node_modules, reference_corpus or qa-evidence.", "verificationMethod": "Unit test src/core/repo/gameDetection.test.ts with a read-recording fake FS."},
 {"startingCondition": "Fixtures: package.json with only `three`; package.json with `@babylonjs/core`; root Game.yyp; .uproject with EngineAssociation \"{GUID}\"; only Assets/ without ProjectSettings.", "action": "Call detectGameEngine.", "expectedResult": "three.js and Babylon.js → confidence low; GameMaker → medium; Unreal → version null, label 'Unreal (source build)'; Assets/ alone → null.", "verificationMethod": "Unit test gameDetection.test.ts."},
 {"startingCondition": "Single-repository project and a folder-of-repositories project with two entries; caller role without project.gamedev capability in one case.", "action": "set_gamedev_skills on, off, then auto (with repo for the folder case); then get_project.", "expectedResult": "On/Off stored in project.json (per repository when repo given); Auto removes the key; unknown repo refused; unauthorised role refused; get_project shows setting, detected and active.", "verificationMethod": "Unit test src/core/commands/gamedevSkills.test.ts."},
 {"startingCondition": "gamedevGuidance inputs: (a) nothing active; (b) Unreal 5.8 active with vendor skill path; (c) Unity active; (d) pygame active.", "action": "Call gamedevGuidance.", "expectedResult": "(a) null; (b) names Unreal 5.8, router/SKILL.md path, unreal-mcp SKILL.md path, Unreal MCP surface line and the subordination sentence; (c) Unity CLI surface line, no Unreal path; (d) no surface line.", "verificationMethod": "Unit test src/core/gamedevGuidance.test.ts."}
]}
```

### DM-641 (chat instructions): KEEP text; add testCases

```json
{"DM-641": [
 {"startingCondition": "terminalInstructions called with gamedev Markdown containing '## Video game project' and a router path, for each provider kind (claude, codex, cursor, omp, autonomous, custom).", "action": "Build the instructions text.", "expectedResult": "The section appears exactly once, after the collaboration policy and before task-specific guidance, for every provider kind.", "verificationMethod": "Unit test extending src/main/terminals/terminalFiles.test.ts."},
 {"startingCondition": "terminalSessions rig with a folder chat in a fixture Unity folder, a folder chat in a non-game folder, a project-less chat (reach set), and the Unity folder set Off.", "action": "Start each chat.", "expectedResult": "Only the Unity Auto chat's instructions file contains the section; the other three do not.", "verificationMethod": "Unit test terminalSessions.gamedev.test.ts asserting written file contents."},
 {"startingCondition": "Fixture Unity folder active, but gamedevPackRoot points to a missing folder.", "action": "Start a chat.", "expectedResult": "Chat starts; section omitted; exactly one warning logged.", "verificationMethod": "Unit test asserting launch success, file contents and log calls."}
]}
```

### DM-642 (packets and role guides): KEEP text; add testCases

```json
{"DM-642": [
 {"startingCondition": "Fixture Unity project with a scratch epic and a ready ticket; gamedevPackRoot set.", "action": "claim_ticket through the command layer.", "expectedResult": "Packet has gamedev.instructions naming Unity and the router path; all pre-existing packet fields and hashes unchanged versus a non-gamedev baseline.", "verificationMethod": "Unit test extending src/core/commands/execution.test.ts."},
 {"startingCondition": "Same project set Off; a non-game project; a folder of repositories where only repo B is Unreal and the ticket targets repo B.", "action": "claim_ticket in each.", "expectedResult": "Off and non-game packets have no gamedev field; folder case names Unreal for repo B only.", "verificationMethod": "Unit test in execution.test.ts."},
 {"startingCondition": "Kanban card in a fixture Unreal folder.", "action": "Claim the card.", "expectedResult": "KanbanPacket carries gamedev.instructions naming Unreal.", "verificationMethod": "Unit test extending src/core/commands/kanban.test.ts."},
 {"startingCondition": "skills/orchestrator.md, worker.md and reviewer.md after the change; SKILLS_VERSION bumped.", "action": "Run src/mcp/skills.test.ts.", "expectedResult": "Tests find the phrases telling orchestrators to pass gamedev.instructions verbatim and workers/reviewers to follow it.", "verificationMethod": "vitest src/mcp/skills.test.ts."}
]}
```

### DM-643 (folder card): AMEND (small)
- **Append to In scope:** "Below the detection line, show the engine's official agent surface name from the DM-640 table (e.g. 'Agent surface: Unreal MCP'), and in an Unreal folder 'Epic unreal-mcp skill <commit7>'."
- Source: [EB pick 6 'connection hint'].

```json
{"DM-643": [
 {"startingCondition": "fakeDm returns a project with Unity 6000.3.2f1 detected (Auto) and pack SOURCE v2.0.0.", "action": "Render GamedevCard.", "expectedResult": "Shows 'Video game: Unity 6000.3.2f1 (ProjectSettings/ProjectVersion.txt)', 'Agent surface: Unity CLI', 'gamedev skills v2.0.0' and Auto selected.", "verificationMethod": "Component test GamedevCard.test.tsx."},
 {"startingCondition": "Card rendered for the Unity project.", "action": "Click Off.", "expectedResult": "set_gamedev_skills called with setting off; card re-renders with Off selected.", "verificationMethod": "Component test with fakeDm spy."},
 {"startingCondition": "Folder of repositories: repo A three.js (low confidence), repo B nothing detected.", "action": "Render the card.", "expectedResult": "Lists both repositories; A shows the low-confidence hint 'three.js dependency; set Off if this is not a game'; B shows 'Not detected'.", "verificationMethod": "Component test."}
]}
```

### DM-644 (docs): AMEND (small)
- **Append to In scope:** "Document the vendor-skill source (NEW-1), the per-engine agent-surface table (DM-640), and the refresh command for both sources."
- Docs only, so no testCases.

### DM-637 (Sprint 2 acceptance): AMEND
- **Replace c1 with:** "docs/decisions/0007-skitarii-artis-toolchain.md exists with all eleven answers (DM-645), and its recommendations match what the sprint's tickets implemented (reviewer cross-check noted in evidence)."
- **Replace c2 with:** "On the GPU machine, a Skitarii chat in the fresh UE project shows the Blender server and an HTTP Unreal MCP server (`http://127.0.0.1:<project port>/mcp`) in `/mcp list`, and a Skitarii chat in this repository shows neither. Neither project root contains a `.mcp.json` written by setup (captures and `git status` attached)."
- **Replace c4 with:** "With Tripo enabled and a cap of 1, Artis generates one base mesh through the Tripo CLI proxy, logged in ArtStaging/provenance.json with task_id, model and credits. The second billable request is refused with the cap message and never reaches Tripo (evidence attached)."
- **Replace c5 with:** "In the fresh UE 5.8 and Unity 6.3 projects, the editor connection is set up from the card after the shown project-file edit. For UE that means `ModelContextProtocol` + `AllToolsets` in the `.uproject` and the editor started with `-ModelContextProtocolStartServer -ModelContextProtocolPort=<port>`. For Unity it means a detected or installed Unity CLI ≥1.1.0 <2 and `com.unity.pipeline`. Artis imports an FBX into /Game/ArtStaging and Assets/ArtStaging respectively (engine screenshots attached)."
- **Replace c6 with:** "End-to-end on the GPU machine: Artis builds a character from a Tripo base (or a person-approved CC0 base), Rigify-rigs it, and attaches front, three-quarter and side renders taken before export with mcp-for-blender's `look` tool. The export passes the asset gate, with the gate report attached."
- **Replace c7 with:** "The same character plays a retargeted CMU BVH walk cycle as an in-place loop in both engines, with no visible popping at the loop seam. The cleanup report shows the foot-slide metric dropping after foot-lock. Engine captures are taken through the official connection (Unity `capture_game_view`/`capture_scene_view`, the Unreal method recorded in DM-645 Q10) and attached."
- **Replace c8 with:** "Optional: if a learned auto-rig was accepted (DM-652), a non-humanoid sample rigged by it deforms correctly in a Blender render (render attached). Otherwise it is noted as not delivered."
- Keep c3 and c9.
- Sources: [EB §2.1–2.4], [A3 §1.1–1.3], [AN §1.1], [BQ §2.4], [FC2 #1–#3, #9].

### DM-645 (Artis toolchain investigation): AMEND
Pure investigation, so no testCases. Its GO/NO-GO limits stay. **Raise the time limit to 210 minutes** for the extra questions.
- **Replace Q2 with:**
  - "**mcp-for-blender.** Pin PyPI `mcp-for-blender` 2.3.4 (or a newer version, recorded).
  - Confirm on Blender 5.2.x:
    - `uvx mcp-for-blender install-addon` with `BLENDERMCP_ADDONS_DIR=<app-owned Blender user scripts/addons>` installs the addon without touching the person's Blender;
    - the addon server auto-starts on port 9876 (or `BLENDER_PORT`);
    - `DISABLE_TELEMETRY=true` in the server env disables telemetry;
    - with no `BLENDERMCP_*_API_KEY` set and the Sketchfab/Hyper3D/Hunyuan/Meshy/World Labs toggles off, only Poly Haven remains;
    - the `look` tool names and the `angles` multi-view mode work.
  - Whether Windows Smart App Control blocks the `mcp-for-blender.exe` launcher, and whether `py -m blender_mcp` works as the fallback.
  - Whether `BLENDER_MCP_SAFE_MODE=1` blocks the bpy helpers.
  - **Also probe the Blender Lab official MCP** (extension `mcp`, GPL-3.0-or-later, Blender ≥5.1, default port 9876): whether it runs side by side on a second port, and whether its `*_for_cli` background tools suit headless checks. Record a port plan. Recommend keep/switch; any switch goes to the person."
- **Replace Q3's first sentence with:** "**Blender install.** Portable zip URL and SHA-256 for **Blender 5.2.x** (5.2.5 windows-x64 zip and `.sha256` published 2026-11-24; record whether 5.2 is the LTS line)."
- **Replace Q5 with:**
  - "**Tripo CLI.** Pin npm `tripo-cli` (0.11.4 at research time; MIT; requires **Node ≥22.12.0**).
  - Confirm:
    - `tripo mcp` as the MCP server, with env `TRIPO_API_KEY`, `TRIPO_REGION=ov`, `TRIPO_HOME=<per-chat dir>`, `TRIPO_NO_UPDATE_CHECK=1`, `TRIPO_ANALYTICS_ENABLED=0`;
    - which MCP tools are billable, and that `task_id` identifies a generation;
    - that an app-owned stdio proxy counting billable `tools/call` can enforce the cap, reconciled with `GET /v3/account/usage/history`;
    - model ids `P2-20260801` (props/characters, `quad=true`) and Rigging `v3.0-20260909` (the default rig model is older, so it must be requested explicitly).
  - Record that `tripo-mcp` (PyPI 0.1.2, alpha, idle since 2025-04) is **not** used."
- **Replace Q6 with:**
  - "**Unreal MCP (UE 5.8, Experimental).** Confirm that enabling plugins `ModelContextProtocol` **and** `AllToolsets` in the `.uproject` `Plugins` array exposes tools (Toolset Registry auto-enabled).
  - Confirm that `-ModelContextProtocolStartServer -ModelContextProtocolPort=<N>` starts the server without changing the person's Editor Preferences.
  - Confirm the transport: Streamable HTTP/SSE at `http://127.0.0.1:<N>/mcp`, no stdio.
  - Confirm that OMP reaches it through an HTTP `mcpServer` overlay entry; tool search exposes `list_toolsets`, `describe_toolset` and `call_tool`.
  - Whether `ModelContextProtocol.EnableAnalytics` can be turned off from the command line.
  - FBX import into `/Game/ArtStaging` through it.
  - Never run `GenerateClientConfig` (it writes `.mcp.json` into the project root)."
- **Replace Q7 with:**
  - "**Unity CLI 1.x.** Detect an existing Hub-installed `unity` first. Otherwise record a pinned install through `winget install Unity.CLI` (MSIX), with `SHA256SUMS.asc` verification when the script route is used. Pin `>=1.1.0 <2`.
  - Record whether `unity auth login` (browser sign-in, person-only) is needed before `unity pipeline install`.
  - Record what `unity pipeline install` writes to `Packages/manifest.json`, and whether it also installs the `unity-pipeline` agent skill into agent clients' skill folders. If so, record how to stop or confine that.
  - Record the analytics opt-out env, and `UNITY_NO_AGENT_HINTS`.
  - Record how an agent imports a model and makes a prefab from `Assets/ArtStaging/` with `unity command`/`unity eval`.
  - Record whether `unity mcp --tools <list>` works as a stdio `mcpServer` overlay entry.
  - Record `capture_game_view`/`capture_scene_view`, and how to stop the whole-desktop fallback capture from entering evidence."
- **Replace Q8 with:**
  - "**Learned auto-rig on WSL2.** Record WSL2 + CUDA availability and the GPU's VRAM.
  - SkinTokens (MIT; needs at least 14 GB; Python ≥3.11, CUDA ≥12.1, flash-attn): one end-to-end run on a sample `.glb` if VRAM ≥14 GB.
  - UniRig (MIT; needs at least 8 GB): the same run as fallback.
  - Record weights size and the weight licence shown on Hugging Face.
  - Record Tripo Rigging v3.0 (`rig_type`, `spec`) as a hosted non-humanoid alternative (credits, under the cap)."
- **Replace Q9's text with:** "**Capability engine fit.** Read the completed Capabilities epic's descriptor type and installer, and list the exact additions needed for:
  - archive downloads;
  - `uv tool` packages;
  - a **detect-only / winget** source (Unity CLI);
  - an optional `mcpServer` spec with two forms: `{type:'stdio', command, args, env}` and `{type:'http', url, headers}`, with env and headers resolved from the secret store."
- **Append Q10:** "**Engine capture and build entry points.** Record for UE 5.8 and Unity 6.3:
  - an agent-driven editor/game-view screenshot command through the official connection;
  - the supported packaged-build command (`unity build --target StandaloneWindows64 --output-path …`, `RunUAT BuildCookRun -project=… -platform=Win64 -configuration=Development -build -cook -pak -stage`);
  - the pre-build hook location each engine supports, for DM-657 (Unity `IPreprocessBuildWithReport`, a UAT/BuildGraph pre-step; both are unverified)."
- **Append Q11:** "**Licences of motion sources.** Confirm and record:
  - CMU mocap allows commercial use;
  - Mixamo Additional Terms §1 forbid using Mixamo content or output for AI/ML;
  - the deny-list in AN §1.5 (SMPL/AMASS/LAFAN1/GVHMR/FlowHMR/HY-Motion/Kimodo-SMPLX).

  These go into the runbook."
- **Replace acceptance c1 with:** "docs/decisions/0007-skitarii-artis-toolchain.md answers all eleven questions with the command run and observed output, pins and checksums."
- **Replace c4 with:** "The learned auto-rig on WSL2 is recorded as working (one rigged sample, VRAM noted) or not, with the failing step."
- Sources: [FC1 #4–#10], [FC1-S 1–7], [FC2 #1–#12, #16], [EB §2.1–2.6, §3.1, §3.4], [A3 §1.1, §1.2, §1.5, §1.6, §2.1], [BQ §2.1–2.5], [AN §1.5].

### DM-646 (extension package, per-chat MCP): AMEND
- **Replace the In-scope sentence** "Capability descriptors gain an optional `mcpServer` spec (command, args, env from the secret store) in the Capabilities engine." **with:** "Capability descriptors gain an optional `mcpServer` spec in one of two forms, `{ type: 'stdio', command, args, env }` or `{ type: 'http', url, headers }`. Env values and headers are resolved from the secret store. The URL may carry a per-project port (Unreal MCP). The overlay is the only place MCP config is written. Setup never runs an engine's or tool's own client-config generator, because those write into the repository (e.g. Unreal `GenerateClientConfig`)."
- **Append to Tests:** "Overlay writer emits an HTTP entry for a URL-form spec and a stdio entry for a command-form spec. No header secret appears in clear text outside the private (0600) per-chat file."
- Sources: [EB §2.2, §2.3], [CT §1b DM-646], [FC2 #3].

```json
{"DM-646": [
 {"startingCondition": "OMP chat in a fixture Unity folder (active) with an enabled capability whose mcpServer is stdio; a non-game folder chat with the same capability enabled.", "action": "Build terminalLaunchSpec argv and write the overlay for each.", "expectedResult": "Both argv include -e <resources>/skitarii/extension (package directory); only the game-folder chat gets the per-chat overlay -e with the stdio server; the non-game chat gets none.", "verificationMethod": "Unit test extending terminalLaunchSpec.test.ts."},
 {"startingCondition": "Enabled Unreal capability with mcpServer {type:'http', url:'http://127.0.0.1:8123/mcp'} in an active Unreal fixture folder.", "action": "Write the per-chat overlay.", "expectedResult": "Overlay contains an HTTP server entry with that URL; no .mcp.json exists in the fixture repository afterwards.", "verificationMethod": "Unit test on the overlay writer plus fixture directory listing."},
 {"startingCondition": "Capability with env/header secrets stored in the secret store.", "action": "Write the overlay.", "expectedResult": "Secrets referenced through env indirection, or written only into the per-chat file with mode 0600; no secret string found in any tracked file or the instructions file.", "verificationMethod": "Unit test asserting file mode and a grep over written files."},
 {"startingCondition": "Packaged and development layouts.", "action": "Call skitariiExtensionPath.", "expectedResult": "Returns the package directory (not index.ts) in both layouts.", "verificationMethod": "Unit test ompSkitariiExtension.test.ts."}
]}
```

### DM-647 (Blender, uv, mcp-for-blender): AMEND
- **Replace the `mcp-for-blender` register bullet with:**
  - "`mcp-for-blender` (uv tool, pin from the decision record, 2.3.4 at research time): installs the server; installs and enables the addon through `install-addon` with `BLENDERMCP_ADDONS_DIR` pointing into the chosen Blender's (app-owned or isolated) scripts folder; sets the addon server to start with Blender.
  - Declares its stdio `mcpServer` spec with env `DISABLE_TELEMETRY=true`, and **never** passes any `BLENDERMCP_*_API_KEY`. Third-party generator and library toggles other than Poly Haven stay off, so DM-648's cap cannot be bypassed and the Sketchfab/Hyper3D non-goals hold.
  - Fallback launcher `py -m blender_mcp` when Smart App Control blocks the `.exe`.
  - Port plan from the decision record (9876 is also the Blender Lab MCP default)."
- **Replace in the `blender` bullet** "offer the portable install only when none is found" **with** "offer the portable **Blender 5.2.x** install (pinned zip + SHA-256) only when no supported Blender (version per the decision record) is found."
- **Append to In scope:** "Poly Haven API terms: requests carry a unique DM User-Agent where DM calls the API itself, and the folder card and `provenance.json` say assets came from Poly Haven." (Whether mcp-for-blender sets its own UA is unverified [FC1 #16]; DM-645 Q2 records it.)
- Sources: [A3 §1.2, §2.1], [FC1 #4, #5, #16], [FC2 #9, #10, #12].

```json
{"DM-647": [
 {"startingCondition": "Archive descriptor for a fixture zip whose SHA-256 does not match the pin; second fixture zip containing an entry ../escape.txt and a symlink pointing outside.", "action": "Run the archive installer.", "expectedResult": "Checksum mismatch refused before extraction; escaping entry and symlink refused; nothing written outside the capability folder.", "verificationMethod": "Unit test on the archive installer."},
 {"startingCondition": "uv-tool descriptor for mcp-for-blender pinned to 2.3.4 with a stub uv.", "action": "Install.", "expectedResult": "Stub uv receives `tool install mcp-for-blender==2.3.4` with an isolated tool dir; mcpServer env has DISABLE_TELEMETRY=true and no BLENDERMCP_*_API_KEY variable.", "verificationMethod": "Registration unit test asserting argv and env."},
 {"startingCondition": "Probe finds an existing Blender 5.2 install.", "action": "Run the Blender capability setup.", "expectedResult": "No portable download offered; addon install command targets that Blender's scripts dir via BLENDERMCP_ADDONS_DIR.", "verificationMethod": "Registration unit test with mocked probe."},
 {"startingCondition": "Capabilities installed in an isolated test.", "action": "'Open Blender for Artis', then Stop.", "expectedResult": "Managed Blender starts with the addon socket listening on the planned port; Stop ends only the owned process.", "verificationMethod": "Managed-process test; native proof at sprint acceptance."}
]}
```

### DM-648 (Tripo): AMEND (replace the MCP package)
- **Retitle:** "Register Tripo CLI as a per-folder paid generation capability with a stored key and a per-chat cap enforced by an app-owned proxy"
- **Replace In scope with:**
  - "Register `tripo-cli` (npm, pinned; Node ≥22.12.0) in place of `tripo-mcp`. Its stdio `mcpServer` spec runs an **app-owned proxy** in front of `tripo mcp`. Env: `TRIPO_API_KEY` from the secret store, `TRIPO_REGION=ov`, `TRIPO_HOME=<per-chat dir>`, `TRIPO_NO_UPDATE_CHECK=1`, `TRIPO_ANALYTICS_ENABLED=0`.
  - The capability is off until the person enables it for a folder and enters the key.
  - The per-chat **generation cap** (default 5) counts billable `tools/call` requests in the proxy. At the cap the agent gets a readable refusal, and no request reaches Tripo. Non-billable tools (task status) pass uncounted.
  - Generations record `task_id`, model id and credits in `ArtStaging/provenance.json`.
  - The skill pins models `P2-20260801` (game props/characters, `quad=true`) and, for rigging, `v3.0-20260909`.
  - Descriptor and UI use generic wording ('paid generation API: key, per-chat cap, credit disclosure'), so a sibling epic can register other providers without a second convention.
  - Disclosure: generations spend Tripo credits (shown in USD from 2026-12-01)."
- **Replace c2 with:** "The proxy refuses the billable call after the cap with a message the agent can read, and the refused call never reaches the backend (test). Manual evidence: one real generation on the GPU machine."
- Sources: [A3 §1.1, §1.4, §2.1], [FC1 #6], [FC2 #8, #21], [CT §1b DM-648].

```json
{"DM-648": [
 {"startingCondition": "Tripo capability enabled, cap = 1, proxy in front of a stub `tripo mcp` that records calls.", "action": "Agent calls a billable generation tool twice in one chat.", "expectedResult": "First call forwarded; second refused with a readable cap message; stub records exactly one call.", "verificationMethod": "Unit test on the proxy."},
 {"startingCondition": "Same, cap = 1, after one billable call.", "action": "Agent calls a non-billable tool (task status).", "expectedResult": "Forwarded; counter unchanged.", "verificationMethod": "Unit test on the proxy."},
 {"startingCondition": "Capability installed; fresh chat in the same folder after the previous chat hit its cap.", "action": "Agent calls a billable tool.", "expectedResult": "Forwarded (counter is per chat, starts at zero).", "verificationMethod": "Unit test."},
 {"startingCondition": "Key entered through the card; overlay written for a game-folder chat.", "action": "Scan the overlay, instructions file and repository.", "expectedResult": "Overlay env has TRIPO_ANALYTICS_ENABLED=0 and TRIPO_HOME under the per-chat dir; key read only via the secret store; key string absent from tracked files and the instructions file.", "verificationMethod": "Launch-spec test plus file grep."}
]}
```

### DM-649 (official editor connections): AMEND
- **Replace the first In-scope bullet with:**
  - "Register two capabilities using the decision record's commands.
  - **Unreal MCP (UE 5.8+, Experimental).** After the person confirms the exact edit, a per-project action adds **both** `ModelContextProtocol` and `AllToolsets` to the `.uproject` `Plugins` array. 'Open Unreal for agents' starts the editor with `-ModelContextProtocolStartServer -ModelContextProtocolPort=<per-project port>` and never writes Editor Preferences. The capability declares an HTTP `mcpServer` spec `http://127.0.0.1:<port>/mcp`. Setup never runs `GenerateClientConfig`.
  - **Unity CLI.** Detect a Hub-installed `unity` first; otherwise install the pinned CLI (`>=1.1.0 <2`) through the detect-only/winget source from DM-645 Q9. `unity auth login` is a person-only step shown on the card. After confirmation, run `unity pipeline install` per project (`com.unity.pipeline` into `Packages/manifest.json`). Confine or disable its agent-skill side install as recorded in DM-645 Q7. Declare a stdio `mcpServer` spec `unity mcp --tools <allow-list>` with the analytics opt-out env. The skills prefer `unity command`/`unity eval` over MCP."
- **Append to Tests:** "`.uproject` edit adds both plugins once; launch argv carries the start/port flags; no Editor Preference file and no `.mcp.json` are written; Unity CLI probe prefers an existing install."
- **Replace c1 with:** "In a fresh UE 5.8 project the person confirms the shown edit (both plugins). An agent reaches the editor through the HTTP Unreal MCP entry (evidence: `list_toolsets` output and one editor query captured on the GPU machine)."
- Sources: [EB §1 pick 1–2, §2.1–2.6, NEW ticket C], [FC1 #7, #8], [FC1-S 1–2], [FC2 #1–#7], [BQ §2.1–2.3].

```json
{"DM-649": [
 {"startingCondition": ".uproject fixture without a Plugins array and one with unrelated plugins.", "action": "Apply the Unreal MCP setup, then Revert.", "expectedResult": "ModelContextProtocol and AllToolsets each added exactly once with Enabled true; other JSON unchanged; Revert restores the original bytes.", "verificationMethod": "Unit test on fixtures with byte comparison."},
 {"startingCondition": "Unreal capability enabled for a project with assigned port 8123.", "action": "Build the 'Open Unreal for agents' launch spec and the chat overlay.", "expectedResult": "Editor argv contains -ModelContextProtocolStartServer -ModelContextProtocolPort=8123; overlay has {type:'http', url:'http://127.0.0.1:8123/mcp'}; no Editor Preferences file and no .mcp.json written.", "verificationMethod": "Launch-spec and overlay unit tests with a fixture directory listing."},
 {"startingCondition": "Packages/manifest.json fixture; Unity CLI probe mocked as present at a Hub path.", "action": "Run Unity setup, then Revert.", "expectedResult": "No CLI download attempted; com.unity.pipeline added once; Revert restores the bytes; overlay entry runs `unity mcp --tools …`.", "verificationMethod": "Unit tests on fixtures plus mocked probe."},
 {"startingCondition": "GamedevCard for a Unity fixture and an Unreal fixture.", "action": "Render the connection section.", "expectedResult": "Unity folder offers only the Unity CLI action (with the sign-in note); Unreal folder offers only the Unreal MCP action.", "verificationMethod": "Component test."}
]}
```

### DM-650 (agent + modelling/rigging/sourcing skills): AMEND
- **Append to `artis-blender-pipeline` scope:**
  - "Self-check uses mcp-for-blender's `look` tool (`angles` multi-view; `frames` for animation strips), falling back to a camera render.
  - Engine-side capture after import uses the commands recorded in DM-645 Q10 (Unity `capture_game_view`/`capture_scene_view`; the Unreal method recorded), cropped to the editor window.
  - Every export passes through `artis-asset-gate` (NEW-2) before import."
- **Replace the `artis-asset-sourcing` bullet with:**
  - "`skills/artis-asset-sourcing/SKILL.md`: Poly Haven (CC0; tell the user the asset came from Poly Haven) for props, textures and HDRIs; Tripo for characters and generated bases (respect the cap).
  - When the person approves D3, add CC0 Kenney, ambientCG and Quaternius (CC0 kits only).
  - Every imported or generated asset is logged to `ArtStaging/provenance.json`: source, URL or generation id, licence, date, and for generated assets `generator`, `model` and `weightsLicence`. This follows the pack's `create-game-assets/references/provenance.md`.
  - Refuse output from models whose weight or service licence is non-commercial or territory-restricted (e.g. Hunyuan3D 2.1, CC-BY-NC weights)."
- Sources: [A3 §1.2, §1.3, §2.1, §3.5], [CT §1b DM-650, §2a 2], [FC1 #16], [FC2 #9, #15], [BQ §2.4].

```json
{"DM-650": [
 {"startingCondition": "Shipped agents/*.md and skills/*/SKILL.md in resources/skitarii/extension.", "action": "Run the frontmatter vitest.", "expectedResult": "Every file has name and description; names unique; every autoloadSkills entry (incl. artis-asset-gate) exists; scripts referenced by skills exist.", "verificationMethod": "vitest frontmatter test."},
 {"startingCondition": "Pure preset helper module.", "action": "Run python -m unittest on preset tables.", "expectedResult": "Unity preset: -Z forward, Y up, FBX units scale, leaf bones off; Unreal preset: X forward, Z up, centimetre scale per decision record, leaf bones off, smoothing faces.", "verificationMethod": "Python unittest output in evidence."},
 {"startingCondition": "Provenance helper given (a) a Poly Haven asset, (b) a Tripo generation, (c) a generated asset with weightsLicence CC-BY-NC-4.0.", "action": "Record each.", "expectedResult": "(a) licence CC0 and source Poly Haven; (b) task_id, model P2-20260801; (c) refused with a licence message, nothing recorded.", "verificationMethod": "Python unittest on the helper."},
 {"startingCondition": "Skitarii chat in a game folder on the GPU machine.", "action": "List task agents.", "expectedResult": "skitarii-artis listed with its autoloaded skills.", "verificationMethod": "Captured agent list in evidence."}
]}
```

### DM-651 (retarget + cleanup): AMEND
- **Append to `artis-anim-cleanup` scope:**
  - "**Foot contacts and foot-lock.** A foot or toe is in contact when its height is under a threshold and its horizontal speed is under a threshold, smoothed with a minimum run length (pure-Python helper). During each contact run, pin the IK target to the mean contact position and solve with the Rigify leg IK, blending in and out over 2–4 frames.
  - When the source supplies contact labels, use them instead of detection.
  - Report a foot-slide metric (mm per contact frame) before and after in the mapping report."
- **Append to Context:** "Licence notes: CMU mocap is free for all uses including commercial products. Mixamo Additional Terms §1 forbid using Mixamo content or output to create, train, test or improve AI/ML systems; Mixamo clips are retarget input only."
- **Append c4:** "Foot-lock reduces drift inside planted windows to ≤2 mm on a synthetic curve and lowers the foot-slide metric on the bundled CMU walk (unittest plus smoke)."
- Sources: [AN §1.1, §2a 1, §1.5], [A3 §2.1 Mixamo row], [FC2 #16].

```json
{"DM-651": [
 {"startingCondition": "Bone-name fixtures for Mixamo (mixamorig:Spine1), CMU BVH, Unreal mannequin (pelvis, spine_01) and Biped (Bip01_Spine1), plus one ambiguous and one unknown bone.", "action": "Run the pure bone matcher.", "expectedResult": "All required canonical bones mapped; ambiguous name resolved by hierarchy; unknown bone listed as unmapped.", "verificationMethod": "Python unittest (no bpy)."},
 {"startingCondition": "Synthetic rotation curves whose last 4 frames differ from frame 0; a curve with marked anticipation/impact keys.", "action": "Run loop-seam blend and decimation (error 0.001).", "expectedResult": "First and last frames match within tolerance; marked keys preserved after decimation.", "verificationMethod": "Python unittest."},
 {"startingCondition": "Synthetic foot curve with 3 cm drift inside a 20-frame planted window and a swing phase above thresholds.", "action": "Run contact detection and foot-lock math.", "expectedResult": "Window detected within ±1 frame; drift ≤2 mm after lock; no contact flagged in the swing phase.", "verificationMethod": "Python unittest."},
 {"startingCondition": "GPU machine; bundled tiny CMU BVH and a Rigify rig.", "action": "Run tests/smoke_retarget.py headless (blender --background --python).", "expectedResult": "Expected bone count and frame range, no NaN rotations, foot-slide metric reported lower after cleanup, in-place loop and root-motion variants written.", "verificationMethod": "Smoke output in evidence."}
]}
```

### DM-652 (optional auto-rig): AMEND (subject to D4)
- **Retitle:** "Register a learned auto-rig through WSL2 as an optional capability (SkinTokens, fallback UniRig)"
- **Replace Context with:** "Optional by the person's decision. UniRig's upstream now names **SkinTokens** (MIT, needs at least 14 GB VRAM) as its successor; UniRig (MIT) needs at least 8 GB, and its full checkpoints are still 'planned'. Both need flash-attn/spconv-class builds, so they run in WSL2 on the GPU machine (WSL2 is an inference, not upstream-documented). Model choice follows DM-645 Q8 and the GPU's VRAM. Rigify stays the required path."
- **Replace the wrapper name** `unirig-rig <in.glb> <out.fbx>` **with** `autorig <in.glb> <out.fbx>` (backend recorded in the capability).
- Sources: [A3 §1.6, §3.2], [FC1 #9, #10], [FC1-S 3], [FC2 #11].

```json
{"DM-652": [
 {"startingCondition": "Windows paths with spaces and non-ASCII characters (C:\\Users\\Ana Ö\\in.glb).", "action": "Run the autorig wrapper's path converter and argument builder.", "expectedResult": "Produces correct /mnt/c/... paths, safely quoted for wsl.exe.", "verificationMethod": "Unit test."},
 {"startingCondition": "Probe with WSL2 absent (mocked), and with WSL2 present but nvidia-smi reporting 12 GB.", "action": "Run the capability probe with backend SkinTokens.", "expectedResult": "First: 'unavailable: WSL2 not found' without error. Second: SkinTokens reported unsupported (<14 GB) and UniRig offered if configured.", "verificationMethod": "Unit test with mocked commands."},
 {"startingCondition": "GPU machine, capability set up per decision record.", "action": "autorig a sample non-humanoid .glb and import into Blender.", "expectedResult": "Skeleton and weights present; deformation render looks correct.", "verificationMethod": "Render attached as evidence."}
]}
```

### DM-653 (routing + runbook): AMEND (small)
- **Append to runbook scope:** "Telemetry switches set by DM (mcp-for-blender, Tripo CLI, Unity CLI, Unreal MCP analytics); the Unity sign-in step; the Unreal per-project port; the motion and asset licence deny-list (AN §1.5, A3 §2.1, Hunyuan3D territory clause); the Blender MCP port plan."
- Sources: [AN §1.5], [A3 §1.2], [EB §3.1, §3.4], [FC2 #15, #16].

```json
{"DM-653": [
 {"startingCondition": "skills/orchestrator.md and skills/planner.md with the new routing text; SKILLS_VERSION bumped.", "action": "Run src/mcp/skills.test.ts.", "expectedResult": "Tests find: in OMP, tickets with skill 3d-art spawn skitarii-artis with the packet incl. gamedev; in other hosts, Artis is OMP-only; planner tags 3D tickets 3d-art and asks for turnaround screenshots.", "verificationMethod": "vitest src/mcp/skills.test.ts."},
 {"startingCondition": "OMP orchestrator run on a scratch epic with one 3d-art ticket (GPU machine).", "action": "Let the orchestrator dispatch.", "expectedResult": "It spawns the skitarii-artis task agent for that ticket.", "verificationMethod": "Transcript excerpt in evidence (DM-637 c9)."}
]}
```

### DM-638 (Sprint 3 acceptance): AMEND (small)
- **Replace c2 with:** "On the GPU machine REA and AssetRipper install from the app. AssetRipper's headless local server starts bound to 127.0.0.1. A Skitarii chat in the game folder lists REA tools (captures attached)."
- **Append to c4:** "Supported builds are `unity build` and `RunUAT BuildCookRun`, as recorded in DM-645 Q10 and DM-654."
- Sources: [FC1 #12], [BQ §2.5].

### DM-654 (harvest investigation): AMEND
Investigation, so no testCases.
- **Replace Q2 with:** "**AssetRipper**: pin the release (2.0.0, 2026-08-24, at research time; GPL-3.0). Its headless mode is a local web/API server with MCP tools and no browser, not a one-shot CLI (issue #2400 is open). Record how to launch it bound to 127.0.0.1, then load a Unity title's `*_Data` folder and export AnimationClips and Avatars through its HTTP API or MCP tools, plus the output layout."
- **Append to Q1:** "Record which native backend works on Windows (Ghidra, IDA or Kuna; Hopper is not a Windows option), and decline REA's offer to install Hopper. Do not use REA's GitHub star count as a quality signal."
- **Append to Q3:** "Pin CUE4Parse by commit (Apache-2.0, no release checked)."
- Sources: [FC1 #11, #12, #14].

### DM-655 (REA + AssetRipper capabilities): AMEND
- **Replace the `assetripper` bullet with:** "`assetripper` (archive source, pinned release) is registered as a **managed process**: the headless local server bound to 127.0.0.1, with its HTTP/MCP endpoint declared as an HTTP `mcpServer` spec when the decision record shows MCP works, otherwise driven by a small app-owned script over HTTP. GPL-3.0: downloaded from upstream on the person's confirmation and run as a separate process; never redistributed or linked. The disclosure says so."
- Sources: [FC1 #12, FC1-S 4].

```json
{"DM-655": [
 {"startingCondition": "Registration for rea (npm) pinned per decision record.", "action": "Build its descriptor and overlay entry.", "expectedResult": "Pinned npm version; stdio mcpServer spec present; Ghidra/Java dependency pinned with checksum; Hopper install not offered on Windows.", "verificationMethod": "Registration unit test."},
 {"startingCondition": "Registration for assetripper pinned to the recorded release.", "action": "Build the managed-process launch spec.", "expectedResult": "Archive source with SHA-256; launch args select headless mode bound to 127.0.0.1; disclosure text says upstream download, GPL-3.0, not redistributed.", "verificationMethod": "Registration unit test."},
 {"startingCondition": "GPU machine, game folder, both capabilities enabled.", "action": "Start a Skitarii chat and run /mcp list.", "expectedResult": "REA tools listed; AssetRipper server reachable on loopback only.", "verificationMethod": "Captures in evidence."}
]}
```

### DM-656 (ue-anim-extract CLI): AMEND (small)
- **Replace the licence bullet with:** "Apache-2.0 notices (LICENSE and any NOTICE) for CUE4Parse and CUE4Parse-Conversion, pinned by commit, go in `THIRD_PARTY_NOTICES.md` when the binary is redistributed."
- Source: [FC1 #14].

```json
{"DM-656": [
 {"startingCondition": "ue-anim-extract with argument sets: `list <dir>`, `list <dir> --aes-key-file k.txt`, `export <dir> a b --out o --format psa`, and an invalid `--format fbx`.", "action": "Parse arguments.", "expectedResult": "First three parse to the expected options; invalid format rejected with usage and non-zero exit.", "verificationMethod": "dotnet test."},
 {"startingCondition": "Stub provider exposing one USkeleton and two UAnimSequence entries.", "action": "Run list.", "expectedResult": "JSON array with skeleton and sequence paths in the documented shape.", "verificationMethod": "dotnet test."},
 {"startingCondition": "Person's owned UE title installed on the GPU machine (key file supplied by the person if needed).", "action": "list then export one sequence as glTF or psa into reference_corpus/.", "expectedResult": "Clip file written; no key discovery attempted.", "verificationMethod": "Command output and file listing in evidence."}
]}
```

### DM-657 (corpus quarantine): AMEND
- **Replace the first sentence of "Supported game-build enforcement" with:** "Use the same corpus checker before packaging in the supported builds: Unity 6.3 `unity build --target StandaloneWindows64 --output-path …` (or `--profile`) and UE 5.8 `RunUAT BuildCookRun -project=… -platform=Win64 -configuration=Development -build -cook -pak -stage`. Use the hook locations verified in DM-645 Q10 and DM-654 (candidates `IPreprocessBuildWithReport` and a UAT/BuildGraph pre-step, unverified)."
- **Append to In scope:** "Add `qa-evidence/` to the default skip list of `check`."
- Source: [BQ §2.5, §1 rank 1–2].

```json
{"DM-657": [
 {"startingCondition": "Fixture repo with .gitignore lacking reference_corpus/.", "action": "Run corpus.mjs init twice.", "expectedResult": "reference_corpus/ created; exactly one reference_corpus/ line in .gitignore.", "verificationMethod": "vitest."},
 {"startingCondition": "Manifest with one original and one derived entry; derived file copied to Assets/Anim/x.fbx; clean fixture otherwise.", "action": "Run corpus.mjs check on the contaminated and clean trees.", "expectedResult": "Contaminated: non-zero exit naming Assets/Anim/x.fbx; clean: exit 0.", "verificationMethod": "vitest."},
 {"startingCondition": "Artis export step with a contaminated Content/ tree.", "action": "Run the export helper.", "expectedResult": "Stops before writing, naming the path.", "verificationMethod": "Unit test on the helper's check call."},
 {"startingCondition": "Isolated Unity 6.3 and UE 5.8 fixtures on the GPU machine.", "action": "Run unity build and RunUAT BuildCookRun clean, contaminated, then after removal.", "expectedResult": "Clean builds succeed; contaminated builds fail before packaging naming the path; removal restores success.", "verificationMethod": "Native build logs and exit codes in evidence."}
]}
```

### DM-658 (harvest skill): AMEND (small)
- **Replace** "AssetRipper for Unity" **with** "AssetRipper for Unity (driven through its local headless server's HTTP/MCP API per the decision record)".
- Source: [FC1 #12].

```json
{"DM-658": [
 {"startingCondition": "artis-anim-harvest SKILL.md and its scripts added.", "action": "Run the frontmatter vitest.", "expectedResult": "New skill parsed; every referenced script exists.", "verificationMethod": "vitest frontmatter test."},
 {"startingCondition": "GPU machine; person's owned Unity and Unreal titles.", "action": "Follow the skill to extract one clip each and retarget onto a Rigify rig.", "expectedResult": "Two clips in reference_corpus/ with manifest entries (corpus.mjs record) and a retargeted turnaround render.", "verificationMethod": "Manifest excerpt and renders in evidence."}
]}
```

### DM-659 (combat timing): KEEP text; add testCases

```json
{"DM-659": [
 {"startingCondition": "Complete example move JSON with valid wind-up/active/recovery ranges, transitions and foot-lock intervals.", "action": "Validate against frame-data.schema.json via validate.mjs.", "expectedResult": "Valid; exit 0.", "verificationMethod": "vitest."},
 {"startingCondition": "Example with overlapping active and recovery ranges; another with a negative frame.", "action": "Run validate.mjs.", "expectedResult": "Each rejected with a message naming the field; non-zero exit.", "verificationMethod": "vitest asserting exit codes and messages."},
 {"startingCondition": "GPU machine; person's owned game.", "action": "Artis writes reference_corpus/timing/<move>.json for a chosen attack.", "expectedResult": "Validates; every value cites an address or asset path.", "verificationMethod": "File and validator output in evidence."}
]}
```

### DM-660 (harvest runbook): KEEP. Docs only, so no testCases.
- **Append to In scope:** "AssetRipper runs as a local headless server, not a CLI."

### Tickets with no testCases
DM-636, DM-637 and DM-638 are acceptance tickets. DM-645 and DM-654 are investigations (decision record). DM-644 and DM-660 are docs only.

---

## (c) New tickets

### NEW-1 (Sprint 1, not optional): Ship Epic's official `unreal-mcp` skill next to the gamedev pack
- **Context:** The third-party pack teaches engine code, not how to drive the official bridges. Epic publishes the `unreal-mcp` skill under MIT (`EpicGames/unreal-engine-skills-for-claude-code-plugin`; 2,042 stars; last commit 2026-10-23; in Anthropic's official plugin marketplace). It teaches Unreal MCP's tool-search contract and setup [EB pick 3, §3.3]. Unity's own skills use the Unity Companion License, which is not OSI, so they are **not** vendored here (D2) [EB §3.6].
- **In scope:**
  - Add source `unreal-vendor` to `scripts/sync-gamedev-skills.mjs` (DM-639). Pin the Epic repository by commit, copy only `skills/unreal-mcp/` plus `LICENSE` into `resources/gamedev-vendor-skills/unreal/`, and write `SOURCE.json`.
  - Never copy the bash SessionStart hook or plugin manifests.
  - `extraResources` entry `gamedev-vendor-skills`.
  - `gamedevPackRoot` companion resolver `vendorSkillsRoot`.
  - `gamedevGuidance` names `…/unreal/unreal-mcp/SKILL.md` for Unreal folders.
  - THIRD_PARTY_NOTICES MIT section.
  - The guidance adds Epic's own warning that `execute_tool_script` runs arbitrary Python in the editor.
- **Out of scope:** Unity vendor skills (D2); setting up Unreal MCP (DM-649); the Claude plugin hook.
- **Source locations:** `scripts/sync-gamedev-skills.mjs`, `package.json` `build.extraResources`, `src/main/gamedev/gamedevPack.ts` (or its `src/shared/` home), `src/core/gamedevGuidance.ts`, `THIRD_PARTY_NOTICES.md`.
- **Tests:** the sync script's source filter and commit refusal; the resolver; the guidance naming the path.
- **Acceptance:**
  - c1: `resources/gamedev-vendor-skills/unreal/` holds exactly `unreal-mcp/`, LICENSE and SOURCE.json with the pinned commit, and no hook.
  - c2: Unreal folder guidance names the skill path; Unity folder guidance does not.
  - c3: THIRD_PARTY_NOTICES carries the MIT text.

```json
{"NEW-1": [
 {"startingCondition": "Fixture of the Epic repo tree with skills/unreal-mcp/, skills/create-toolset/, hooks/session-start.sh, .claude-plugin/ and LICENSE; injected fetch.", "action": "Run sync --source unreal-vendor --commit <sha>.", "expectedResult": "Destination holds unreal-mcp/, LICENSE and SOURCE.json (repository, commit) only; no hooks/ or plugin manifest.", "verificationMethod": "Sync script unit test."},
 {"startingCondition": "Injected fetch returns a different commit than --commit.", "action": "Run sync --source unreal-vendor.", "expectedResult": "Refuses with non-zero exit; destination unchanged.", "verificationMethod": "Sync script unit test."},
 {"startingCondition": "gamedevGuidance inputs: Unreal 5.8 active and Unity active, vendorSkillsRoot set.", "action": "Build guidance.", "expectedResult": "Unreal text names <root>/unreal/unreal-mcp/SKILL.md and the execute_tool_script warning; Unity text names no vendor path.", "verificationMethod": "Unit test gamedevGuidance.test.ts."},
 {"startingCondition": "Packaged Windows artifact of the sprint.", "action": "Inventory resources/gamedev-vendor-skills.", "expectedResult": "SKILL.md, LICENSE and SOURCE.json with the pinned commit present; no hook file.", "verificationMethod": "Artifact inventory at Sprint 1 acceptance (DM-636 c1)."}
]}
```

### NEW-2 (Sprint 2, not optional): Validate, budget-check and LOD every Artis export before engine import (asset gate)
- **Context:** Rev 3 has export invariants but no machine check on the asset itself. Mature MIT/Apache CLIs exist [A3 §1.3, §3.3]:
  - Khronos glTF-Validator (Apache-2.0, `2.0.0-dev.3.10`, a prerelease, so pin by SHA-256);
  - glTF Transform CLI (`@gltf-transform/cli` 4.5.1, MIT);
  - gltfpack (meshoptimizer v1.3, MIT).
- **In scope:**
  - Register `gltf-transform` and `gltfpack` (npm) and `gltf_validator` (archive + SHA-256) as capabilities.
  - Skill `artis-asset-gate` in the Skitarii extension. Every GLB that Artis exports or receives (including Tripo and Poly Haven) runs the validator (fail on errors, report saved next to the asset), then `gltf-transform inspect --format json`, which records triangle, texture, material, skin and animation counts into `provenance.json`. A per-engine budget check follows (triangles, texture size, bone count; defaults in the skill).
  - LOD chain for Unity, Godot and web targets via `gltfpack -si <ratio>`.
  - For UE 5.8, skip geometry LODs and add an import note enabling Nanite (static and skeletal) [A3 §3.3 Nanite row].
  - FBX for engines is exported from Blender, but its GLB twin is what gets validated (no open FBX validator was found).
- **Out of scope:** texture compression for non-web targets; paid tools (Simplygon, QuadRemesher).
- **Source locations:** `resources/skitarii/extension/skills/` (DM-646 package); the capability engine (Capabilities epic, located as in DM-647); `artis-blender-pipeline/SKILL.md`.
- **Tests:** below.
- **Acceptance:**
  - c1: An invalid GLB is stopped with the validator's error code and nothing reaches ArtStaging (test).
  - c2: A 120k-triangle fixture for a Unity target yields LOD0..2, each valid and with LOD0 within budget (test).
  - c3: An Unreal target yields no geometry LODs and a Nanite import note (test).
  - c4: On the GPU machine, the DM-637 character's gate report is attached.

```json
{"NEW-2": [
 {"startingCondition": "Bundled invalid GLB fixture (bad accessor) and pinned gltf_validator.", "action": "Run the asset gate.", "expectedResult": "Gate fails naming the validator error code; report saved; nothing copied to ArtStaging.", "verificationMethod": "Integration test with the pinned validator."},
 {"startingCondition": "Valid 120k-triangle GLB fixture; Unity target; triangle budget 30k.", "action": "Run the asset gate.", "expectedResult": "LOD0..LOD2 written; LOD0 ≤30k triangles per `gltf-transform inspect --format json`; each LOD validates.", "verificationMethod": "Test reading the inspect JSON."},
 {"startingCondition": "Same fixture; Unreal 5.8 target.", "action": "Run the asset gate.", "expectedResult": "No geometry LODs; import instructions set Nanite on.", "verificationMethod": "Test on generated import instructions."},
 {"startingCondition": "Any gated asset.", "action": "Inspect provenance.json.", "expectedResult": "Entry has validator version, report path, triangle and texture counts.", "verificationMethod": "JSON schema test."}
]}
```

### NEW-3 (Sprint 2, optional; only if D5 = yes): Optional text/constraint-to-motion source (NVIDIA Kimodo) feeding retarget and cleanup
- **Context:** Kimodo has Apache-2.0 code and SOMA models under the NVIDIA Open Model License ("commercially usable"; NVIDIA claims no ownership of outputs). Its `kimodo_gen … --bvh` writes BVH and NPZ with `foot_contacts`. It needs about 17 GB VRAM fully on GPU, or `TEXT_ENCODER_DEVICE=cpu` on smaller cards. Its text encoder needs the **gated Meta-Llama-3-8B-Instruct**, which means the person accepts Meta's licence and supplies an HF token. Upstream is Linux-first; on Windows, Docker or WSL2 [AN §1.2, §3], [FC2 #13].
- **In scope:**
  - DM-645 gains an optional probe: install route, pinned commit, model `Kimodo-SOMA-RP-v1.2`, and peak VRAM with the CPU encoder.
  - `kimodo` capability (uv tool from a pinned commit, or Docker per probe). The HF token is stored like the Tripo key. Model cache is app-owned.
  - Model allowlist: SOMA models only; `Kimodo-SMPLX-RP-v1` (NVIDIA R&D licence) is refused.
  - Skill `artis-motion-gen`: prompt → BVH → SOMA names added to the DM-651 bone dictionary → retarget → cleanup using `foot_contacts`.
  - Provenance records `generated: {model, version, seed, prompt, constraints}`.
  - Output constrained by `reference_corpus/` clips is corpus-derived and stays quarantined (DM-657).
- **Out of scope:** training; GEM-X/video-to-motion (deferred); MotionBricks/ARDY.
- **Acceptance:**
  - c1: On the GPU machine, a 4 s walk is generated with the CPU encoder, retargeted and cleaned, and a render is attached.
  - c2: The SMPLX model is refused (test).
  - c3: SOMA joint names map in the bone matcher (test).

```json
{"NEW-3": [
 {"startingCondition": "Capability installed on the GPU machine, TEXT_ENCODER_DEVICE=cpu, HF token stored.", "action": "kimodo_gen \"A person walks forward.\" --duration 4 --seed 7 --bvh --bvh_standard_tpose --output <dir>/walk.", "expectedResult": "Exit 0; BVH and NPZ written; peak VRAM recorded and below the card's capacity.", "verificationMethod": "Command log plus nvidia-smi sample in evidence."},
 {"startingCondition": "SOMA 77-joint BVH name fixture.", "action": "Run the pure bone matcher.", "expectedResult": "Every required canonical bone mapped; none ambiguous.", "verificationMethod": "Python unittest."},
 {"startingCondition": "Skill config requesting Kimodo-SMPLX-RP-v1.", "action": "Run the skill preflight.", "expectedResult": "Refused with a licence message naming the NVIDIA R&D model licence.", "verificationMethod": "Python unittest on the allowlist."},
 {"startingCondition": "Generation whose constraints JSON cites a reference_corpus/ clip.", "action": "Record provenance.", "expectedResult": "Output recorded as corpus-derived in manifest.json; corpus.mjs check fails if it is copied under Assets/.", "verificationMethod": "vitest on corpus.mjs with the derived entry."}
]}
```

---

## (d) Sprint changes

- **Sprint 1.** Goal: replace with "Every agent started in a Unity, Unreal or Godot folder is told the engine, its official agent surface, and reads the pinned gamedev skills router (plus Epic's unreal-mcp skill in Unreal folders); the folder page shows detection and the override." Tickets 7 → 8 (add NEW-1). Entry unchanged ([]). Human checkpoint text: append "In the Unreal fixture, the chat also names Epic's unreal-mcp skill." [EB pick 3, 5, 6]
- **Sprint 2.** Goal: replace "through Blender MCP and the official editor connection" with "through Blender MCP, an asset gate and the official editor connection (Unreal MCP over HTTP, Unity CLI)". Tickets 10 → 11 (add NEW-2), or 12 when D5 adds NEW-3 (optional). Entry: append n3 "The person has a Unity account for `unity auth login` and has accepted any Hugging Face licence gates for optional models they want." Human checkpoint text: append "Check the asset-gate report and that no `.mcp.json` appeared in the project." [EB §2.4], [A3 §1.3]
- **Sprint 3.** Goal unchanged. Tickets unchanged (8). Entry unchanged.
- **No new sprint in this epic.** A Game QA increment is offered as D6, with its spec in the deferred list.

---

## (e) Rationale additions

### Selected approach (append)
- **Vendor skills next to the third-party pack.** Epic's own `unreal-mcp` skill is the operating manual for the connection this epic adopts, and it is MIT. Only the skill folder is vendored; the bash hook and plugin manifest are not [EB §3.3].
- **One `mcpServer` spec with stdio and HTTP forms.** Unreal MCP is HTTP-only and editor-hosted [FC2 #3]. Hosted generators (sibling epic) are remote HTTP too [CT §1b].
- **App-owned proxy for paid-generation caps.** The CLI and MCP have no per-session budget. The proxy is the only enforceable point and works for stdio and remote servers alike [A3 §1.1], [CT §1b].
- **Detect before install** for tools the person may already have through vendor installers (Unity CLI via Hub, Blender) [EB §2.6], [BQ §2.3].

### Risks (append)
- **Telemetry defaults:** mcp-for-blender (anonymous usage, may train AI models), Tripo CLI analytics, Unity CLI first-install and usage analytics, Unreal MCP `EnableAnalytics`. DM sets the documented opt-outs and lists them in the runbook [A3 §1.2, §3.1], [EB §3.1, §3.4], [BQ §3.1], [FC2 #9].
- **Unauthenticated local servers that execute code:**
  - Unreal MCP (`execute_tool_script`, no auth, loopback);
  - Blender socket 9876 (no auth);
  - Unity Pipeline local HTTP.

  All stay bound to loopback, and the runbook states it [EB §3.1], [A3 §1.2].
- **Repository writes by vendor tooling:** Unreal `GenerateClientConfig` writes `.mcp.json`, and `unity pipeline install` may install agent skills into client folders. DM never runs the former and confines the latter (DM-645 Q7) [EB §2.3–2.4].
- **Unity whole-desktop fallback screenshot** can leak other windows into evidence. Crop to the editor window or disable the fallback [BQ §2.4].
- **Experimental and preview churn:** Unreal MCP is Experimental in 5.8. UE 5.9 (Preview 2) enables it by default, still needs `AllToolsets` (UE-412135), and adds toolsets. Keep the 5.8 pin [EB §2.8], [BQ §2.7], [FC1 #7].
- **Generated-asset licences:** model weights and services can be non-commercial or territory-restricted. Hunyuan3D 2.1 excludes the EU, UK and South Korea, and the exclusion also applies to output [FC2 #15]. Provenance records `weightsLicence` and refuses such sources.
- **Port clash:** Blender Lab MCP and mcp-for-blender both default to 9876 [FC2 #10].

### Non-goals (amend)
- **Replace** "Third-party Unity MCP plugins (openclaw), Sketchfab, Hyper3D, Rokoko." **with** "Third-party Unity MCP plugins (e.g. `CoplayDev/unity-mcp`, `IvanMurzak/Unity-MCP`), Sketchfab, Hyper3D, Meshy, Hunyuan3D, Rokoko, and mcp-for-blender's built-in third-party generators." ("openclaw" could not be found [EB §2.7]; the rest per [A3 §1.2, §3.1].)
- **Append:** "Audio, 2D, narrative and localization tooling (sibling epic 'Game content toolchain'). Writing `.mcp.json` or agent client config into the person's repository through vendor generators."

### Rejected alternatives (append, with licence reasons)
- `tripo-mcp`: alpha, idle since 2025-04, needs the Tripo Blender add-on [FC1 #6], [A3 §2.1].
- Hunyuan3D 2.1 / Hunyuan3D-Part local weights: territory licence that also covers output [FC2 #15], [A3 §3.1].
- Stable Fast 3D / SPAR3D: Stability Community License revenue cap; stale [A3 §3.1].
- HY-Motion 1.0: EU/UK/KR exclusion, 24–26 GB VRAM [AN §3].
- GVHMR (non-commercial code), FlowHMR (non-commercial weights), WHAM/4D-Humans/MDM/MoMask (SMPL or HumanML3D non-commercial), AMASS, LAFAN1 (CC BY-NC-ND) [AN §1.5].
- MusicGen/AudioGen, F5-TTS, XTTS-v2: non-commercial weights; recorded for the sibling epic [CT §1a].
- Phaser Game Agent MCP: paid cloud [EB §3.17].
- AltTester (GPL SDK, paid CLI) and GameDriver (commercial) for playtest [BQ §3.15–3.16].
- Horde [BQ §3.20].
- TexturePacker (free tier non-commercial) and EmberGen (GUI-only) [CT §1a].
- Unity's own skills: not vendored without a licence decision (D2) [EB §3.6].

---

## (f) Decisions for the person

| # | Question | Options | Recommendation | Evidence |
|---|---|---|---|---|
| D1 | Extend "official connections only" (decided for Unreal and Unity) to other engines? | (a) Sprint 1 guidance text naming each engine's official surface, installing nothing; (b) also register Roblox Studio MCP and GameMaker `gm-cli` MCP as capabilities in an optional Sprint 2 ticket; (c) nothing | **(a) now** (already in DM-640, no install). Defer (b) to a follow-up epic once a non-Unity/Unreal project exists. | [EB pick 5, §3.8–3.15] |
| D2 | Vendor Unity's official skills (Unity Companion License, "for Unity-dependent projects", not OSI) into every app install? | (i) vendor `Unity-Technologies/skills` at a pin after accepting the licence; (ii) do not vendor; let the confirmed Unity CLI setup install Unity's skill (DM-645 Q7 confines where) | **(ii)**. It avoids redistributing non-OSI text to every user, and Unity's pipeline install already delivers `unity-pipeline`. | [EB §3.6, §2.4] |
| D3 | Widen "Asset sources: Poly Haven and Tripo" to CC0 Kenney, ambientCG and Quaternius (CC0 kits only)? | yes / no | **Yes**. Zero cost, no key, CC0. Poly Haven has few rig-ready characters [INFERENCE], so CC0 character kits reduce Tripo spend. | [A3 §2.2, §3.5], [CT §1b] |
| D4 | Optional auto-rig: keep UniRig or switch to SkinTokens (UniRig's upstream successor)? Also allow Tripo hosted rigging for non-humanoids? | (a) UniRig only (rev 3); (b) SkinTokens if VRAM ≥14 GB, else UniRig; (c) (b) plus Tripo Rigging v3.0 under the cap | **(b)**. Record (c) as available but off by default (credits). | [A3 §1.4, §1.6], [FC2 #11] |
| D5 | Add the optional Kimodo text/constraint-to-motion ticket (NEW-3)? It needs acceptance of Meta's Llama 3 licence and an HF token. | yes (optional ticket) / defer | **Yes, as optional**. It is the only commercially usable generated-motion source found and serves the person's "learn from concrete examples" motivation without training. Defer if they decline the Llama gate. | [AN §1.2, §2a 3], [FC2 #13] |
| D6 | Game QA (build, test, run and capture evidence for any engine): where? | (a) Sprint 4 of this epic; (b) a separate epic depending on this epic's Sprint 1 and Capabilities; (c) insert before Artis, which reorders the confirmed 3-sprint plan | **(b)**. It keeps this epic coherent. The minimum Artis needs (capture commands, build entry points) is already folded into DM-645 Q10, DM-650 and DM-657. | [BQ §1 NEW-S, §2.4–2.5] |
| D7 | Facial and lip-sync (Rhubarb CLI for any engine, MetaHuman audio-driven animation for Unreal): Artis scope or sibling? | (a) optional Sprint 2 ticket here; (b) sibling content epic (with voice/TTS); (c) defer | **(b)**. It needs voice audio, which the sibling epic produces. | [AN §1.3], [FC2 #14] |
| D8 | Blender MCP: if the DM-645 probe shows the Blender Lab official MCP (GPL-3.0, Blender ≥5.1) works better, switch from mcp-for-blender ("Artis is MCP first: mcp-for-blender")? | keep / switch / run both on separate ports | **Keep mcp-for-blender** (`look`, Poly Haven, larger toolset). Use Blender Lab only as a second, headless-check server if the probe shows value. | [A3 §1.5], [FC2 #10] |

No confirmed decision is reversed by this proposal without one of the rows above.

---

## (g) Sibling epic outline: "Game content toolchain: audio, 2D, narrative and localization"

- **Outcome:** in a detected game folder, agents can produce and check non-3D content with pinned, licence-vetted tools. Every generated file is recorded in provenance, including its service or model weight licence.
- **Dependencies:** Capabilities epic; this epic's Sprint 1 (detection, guidance), DM-646 (`mcpServer` stdio/HTTP) and DM-648 (paid-generation proxy convention). Before sizing Sprint A, check whether the vendored pack v2.0.0 already covers audio, 2D and narrative skills [CT §4 last lead].
- **Sprint A (any machine): deterministic content CLIs and skills** [CT §1c N1, N2, N5]:
  - capabilities: `inkjs` (npm; `inkjs-compiler`; MIT, 2.4.0 [FC2 #19]), `jsfxr` (npm, Unlicense), `ysc` 3.3.0 (MIT [FC2 #18]), Tiled (GPL app, maps are the person's), LDtk schema 1.5.3, gettext and translate-toolkit;
  - a **detect-only** Aseprite capability (EULA forbids redistribution [FC2 #20]);
  - skills: `sprite-pipeline`, `level-data`, `narrative-compile`, `sfx-procedural`, `localization`.
  - Deliverable: an agent compiles and checks ink/Yarn, exports Aseprite sheets, validates level JSON and merges PO files, all in fixtures.
- **Sprint B (person's API keys): paid generation APIs** [CT §1c N3]:
  - ElevenLabs SFX/TTS (official MIT MCP; **free plan is non-commercial and needs attribution**, so a plan acknowledgement is required);
  - PixelLab or Retro Diffusion (remote HTTP MCP);
  - all through the DM-648 proxy and cap convention; `ELEVENLABS_MCP_BASE_PATH` set to staging.
- **Sprint C (GPU machine): local generators with a weight-licence allowlist** [CT §1c N4]:
  - ACE-Step 1.5 base model (MIT code and weights, <4 GB; **XL needs ≥12 GB, ≥20 GB recommended** [FC2 #17]);
  - Kokoro-82M (Apache-2.0; espeak-ng fallback is GPL-3.0+, kept as a separate process and never vendored);
  - Stable Audio Open (Community License: registration and under US$1M revenue);
  - optional ComfyUI;
  - the allowlist refuses CC-BY-NC/CPML weights (MusicGen/AudioGen, F5-TTS, XTTS-v2).
- **Candidate from D7:** facial and lip-sync (Rhubarb v1.14.0, MIT [FC2 #14]; MetaHuman audio-driven animation through Unreal's official connection).
- **Deferred there:** FMOD/Wwise authoring connections, Material Maker graph authoring, UE PCG (belongs with Unreal MCP), Chatterbox voice cloning (archived upstream; needs a consent policy).

---

## (h) Deferred / watch list

| Item | Why deferred | Revisit when | Source |
|---|---|---|---|
| Game QA increment (build/test adapters with normalized `summary.json`, run-and-capture harness with Windows-MCP + ffmpeg gdigrab, pixelmatch baselines, optional Sentry/Unreal Insights/RenderDoc) | D6 (b): its own epic | After this epic's Sprint 1 and Capabilities | [BQ §1 NEW-S1..S5] |
| Other-engine capability registrations (Roblox Studio MCP, GameMaker gm-cli MCP, PlayCanvas editor MCP, Godot community `godot-ai`, `bevy_brp_mcp`) | D1 (a) now | A non-Unity/Unreal project appears | [EB pick 5, 7, §3.8–3.15] |
| Video-to-motion spike (GEM-X: model card lists A100 80 GB; MetaHuman Markerless, Experimental; DeepMotion API) | VRAM unproven on 12–16 GB; cloud upload | Consumer-GPU numbers or a person request | [AN §1.4] |
| MotionBricks, ARDY (gated Llama), Audio2Face-3D (UE plugin ≤5.6), Cascadeur, Move API, FreeMoCap | Not scriptable enough, wrong UE version, or rig needs | Engine plugins catch up | [AN §1 table] |
| Local 3D generation (ComfyUI native TRELLIS.2/Pixal3D) | Reference repo needs ≥24 GB on Linux; int8 VRAM, Pixal3D and DINOv3 licences unverified | Licences and VRAM verified | [A3 §1.7] |
| Meshy API (rigging templates incl. Rigify), StableGen, Instant Meshes | Paid plan, GPL GUI add-on, dormant | Second provider needed | [A3 §3.1–3.4] |
| UE 5.9 (Unreal MCP on by default, more toolsets) | Preview only | 5.9 GA: drop the plugin-enable step but keep `AllToolsets` | [EB §2.8], [BQ §2.7] |
| UE IK Retargeter Python batch as an Unreal-side cross-check of the bpy retarget | Useful but adds a second retarget path | After Sprint 2 if bpy retarget quality falls short | [AN §1 pick 5] |
| Unity Build Server licence for agents/containers | Only for build boxes | DM runs Unity headless off the person's machine | [BQ §2.8] |
| Coding-Solo/godot-mcp, Babylon MCP servers, O3DE MCP | Idle, narrow or low adoption | — | [EB §3.11, §3.16, §3.18] |

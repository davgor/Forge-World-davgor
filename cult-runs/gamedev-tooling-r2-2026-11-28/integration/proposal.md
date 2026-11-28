# Integration proposal: game dev epic ep_01m7h1qbqx5r4c5dr6np335310, revision 4

Integrator (slot 5), run 2, 2026-11-28. Base: saved revision 3 (`../gamedev-tooling-2026-11-28/epic-digest.md`, DM-636..DM-660).
Inputs: `findings/{engine-bridges,build-qa-playtest,content-audio-2d,animation-ai,assets-3d}.md`, `review/factcheck.md` (Steps 1–3), `review/critique.md`.

Citation keys:
- **[EB]** engine-bridges, **[BQ]** build-qa-playtest, **[CT]** content-audio-2d, **[AN]** animation-ai, **[A3]** assets-3d.
- **[FC1 #n]** factcheck Step 1 row n; **[FC1-S n]** Step 1 "stale or wrong" item n; **[FC2 #n]** Step 2 row n; **[FC3]** Step 3 (build-qa).
- **[CR id]** critique verdict row (e.g. CR EB1), **[CR MUST n]**, **[CR SHOULD n]**, **[CR COULD n]**, **[CR TC-x]**, **[CR D n]**, **[CR §n]**.
- `§` numbers are the cited file's own section numbers.

## 0. Shape, alignment and disagreements

### Shape (Magos guidance plus Magos structure decision)
- **Sprints.** Three sprints stay, and no sprint is added.
- **Sprint 1** absorbs:
  - detector additions;
  - per-engine "official agent surface" text for Unreal, Unity, Godot, Bevy and Defold.
- **Sprint 2** gets:
  - corrected setup facts and pins (Unreal MCP, Unity CLI, mcp-for-blender, Tripo CLI, Blender 5.2);
  - an `mcpServer` stdio/HTTP union;
  - a default-deny cap proxy;
  - telemetry opt-outs;
  - a widened no-writes guard;
  - Epic's MIT `unreal-mcp` skill, folded into DM-649;
  - foot-lock cleanup;
  - **two** new tickets: NEW-1 asset gate (trimmed) and NEW-2 window-scoped engine capture.
- **Sprint 3** gets the corrected AssetRipper and CUE4Parse facts and the named build entry points for quarantine.
- **Sibling epics.** Game QA and the content toolchain become sibling epic outlines (§g).
- **Test cases.** Every rev-3 implementation ticket gets structured `testCases` (Magos addition).

### Alignment rule applied
Only items the critic rated ADOPT or TRIAL are integrated, under the critic's conditions. TRIAL items enter only as DM-645/DM-654 probes or optional text. Items factcheck marked WRONG were corrected:
- Unity CLI is **1.1.0** [FC2 #4].
- tripo-cli requires **Node ≥22.12.0** [FC2 #8].
- ACE-Step's "<4 GB" holds for the base model only [FC2 #17]; this applies to the sibling epic.

[FC3] reported no WRONG items in build-qa, with three notes:
- Unity CLI command names are unverifiable, so DM-645 Q7 confirms them with `unity --help`.
- Windows-MCP telemetry is on by default.
- gdUnit4 moved to `godot-gdunit-labs/gdUnit4`.

### Changed from my first draft to match the critic
- Epic `unreal-mcp` skill: moved from a Sprint 1 ticket into DM-649 (Sprint 2), with a reviewer reading its setup text [CR EB3a].
- Unity CLI: install is **detect-only** (minimum 1.1.0); no winget or script [CR EB2a].
- Asset gate: LOD generation dropped. The gate does validate + inspect + budget report only, and states that it checks the GLB twin of an FBX [CR AS3].
- Tripo: plain `tripo mcp` (5 tools); the proxy is default-deny and confines paths [CR AS1].
- Kimodo: DM-645 probe only; no implementation ticket [CR AN2, D8].
- A window-scoped capture ticket was added [CR MUST 7, BQ3].
- Roblox and GameMaker surface lines were removed from guidance [CR EB5].
- Card connection hints list only the Unreal and Unity connections [CR EB6].

### Disagreements with the critic
1. **D-numbering, rigging default (critic D3).** The critic recommends Tripo hosted rigging as the *default* optional route, with SkinTokens or UniRig only if VRAM and WSL2 pass. I recommend the reverse precedence: local learned rig first when the DM-645 probe passes, Tripo hosted as the fallback. Evidence:
   - Tripo hosted rigging spends credits under the same cap [A3 §1.4].
   - It uploads the person's meshes to a third party [A3 §3.1 Tripo "Risks: hosted upload of person's meshes"].
   - It emits non-Rigify skeletons [CR §3.3].

   The local route has none of these costs once the probe shows it works. Both precedences are listed in D4 for the person.
2. **No other disagreement.** On Godot text: the critic adopts Godot, Bevy and Defold surface text [CR EB5], and DM-640 below follows that. The critic's TC-W, TC-H, TC-C, TC-P and TC-T are integrated as written, with field names unified to `transport`.

---

## (a) Title, intent/outcome, success criteria

### Title
**Keep:** "Game projects: auto-injected gamedev skills, a Skitarii Artis 3D/animation agent, and animation harvest". The Epic skill is folded into Sprint 2's connection ticket, so the title stays accurate.

### Replacement outcome items (replace `## Outcome` items 1–3; keep the intro and motivation sentences; replace "arms every agent it starts there for game work" with "arms every agent it starts there for game code and 3D/animation work (content tools: see the sibling 'Game content toolchain' epic)" [CR COULD 4], [CT §2a 3])

1. **Gamedev skills, auto-injected (Sprint 1).**
   - The pinned third-party pack `gamedev-skills/awesome-gamedev-agent-skills` ships with the app: v2.0.0, 79 Agent Skills plus a router, Apache-2.0.
   - When a folder's project files fingerprint a game engine, every agent the app starts there is told the detected engine and version, where the pack's router is, and that engine's official agent surface:
     - Unreal: `*.uproject`; surface Unreal MCP;
     - Unity: `Assets/` + `ProjectSettings/ProjectVersion.txt`; surface Unity CLI;
     - Godot: surface headless CLI;
     - Bevy: surface Remote Protocol;
     - Defold: surface editor HTTP API;
     - also Phaser, GameMaker and the router's other signals.
   - The engines without pack skills get "detected; no pack skills".
   - Recipients: hosted chats of every kind, Kanban card chats, and orchestrator-spawned workers and reviewers through execution packets.
   - The folder page shows the detection and an Auto / On / Off override.
2. **Skitarii Artis (Sprint 2).** A specialised Skitarii (OMP) task agent for 3D modelling, rigging and animation.
   - **Blender.** It drives Blender 5.2 through `mcp-for-blender`: MCP first, telemetry off, the addon's built-in third-party generators off.
   - **Sourcing.** Props come from Poly Haven, with its attribution and User-Agent duties. Characters come from Tripo through Tripo's official CLI in MCP mode, behind an app-owned, default-deny cap proxy.
   - **Rigging.** Rigify + automatic weights, plus an optional learned auto-rig.
   - **Animation.** It retargets BVH/FBX mocap with a deterministic bpy pipeline. Cleanup covers root motion, loop seams, foot contacts with foot-lock IK, and decimation.
   - **Checks.** It verifies its work with front / three-quarter / side renders. It validates and budget-checks every export.
   - **Engine placement.** It exports with the detected engine's preset and places assets through the official editor connections:
     - Unreal MCP over HTTP (`ModelContextProtocol` + `AllToolsets`), with Epic's `unreal-mcp` skill;
     - a detected Unity CLI ≥1.1.0 with `com.unity.pipeline`.
   - **Evidence.** It captures window-scoped engine screenshots as evidence.
   - **Toolchain.** The toolchain is installed or detected and set up from the app after confirmation, as capabilities. Setup writes only to app-owned folders, per-chat files and the confirmed project-file edits.
3. **Animation harvest and combat-timing reference (Sprint 3).** Purpose unchanged.
   - Extraction paths:
     - Unity: AssetRipper's local headless web/MCP server;
     - Unreal: an app-owned CLI over the Apache-2.0 CUE4Parse library;
     - proprietary formats: REA-assisted parsers.
   - The quarantine check runs in Artis export/import and before the supported Unity (`unity build`) and Unreal (`RunUAT BuildCookRun`) builds.

Sources: [EB pick 1–6], [A3 §1.1–1.3, §2.1], [AN §1.1], [BQ §2.5], [FC1 #4–#8, #12, #14, #16], [FC2 #1–#12], [CR MUST 1–12].

### Full replacement successCriteria
- **s1:** In a folder whose project files fingerprint a game engine (at least Unreal, Unity and Godot), every agent the app starts there receives:
  - the detected engine and its version;
  - the path of the pinned gamedev skills router;
  - that engine's official agent surface line, where one is defined.

  The receivers are hosted chats of every kind, Kanban card chats, and workers and reviewers through their execution packet. In a non-game folder (this repository) none does.
- **s2:** *(unchanged)* The folder page shows the detected engine, version and signal with an Auto / On / Off override that is stored in .darkmechanicus/project.json and applies on the next chat start or claim.
- **s3:** The pinned gamedev pack (v2.0.0) ships with the packaged app with its Apache-2.0 LICENSE and NOTICE and a THIRD_PARTY_NOTICES entry, and is reproducible with a sync script. From Sprint 2, Epic's MIT `unreal-mcp` skill ships the same way, pinned by commit and without its hook. Nothing is written into the person's repository to deliver either.
- **s4:** On the GPU machine, in a Unity 6.3 and an Unreal 5.8 project, the skitarii-artis agent produces a rigged, animated character through Blender MCP:
  - a Tripo base, or a person-approved CC0 base;
  - a Rigify rig;
  - a retargeted clip, cleaned with foot-lock.

  It inspects a front / three-quarter / side render before export. The export passes the asset gate's validation and budget report, uses the engine preset and is imported through the official editor connection. Window-scoped engine captures are attached as evidence.
- **s5:** Blender, uv, mcp-for-blender, Tripo CLI, the Unreal MCP plugins and the Unity CLI are installed, or detected (Unity CLI: detect only), and set up from the app after confirmation, as capabilities. Setup conditions:
  - Tripo CLI: key in the secret store, per-chat cap through a default-deny proxy.
  - Unreal MCP plugins: `ModelContextProtocol` + `AllToolsets`.
  - Telemetry is opted out wherever the tool allows it.
  - No setup writes outside the app-owned capability folder, per-chat files and the confirmed `.uproject` / `Packages/manifest.json` edits.
- **s6:** Unchanged rev-3 text, with one sentence appended: "The supported builds are `unity build` (Unity CLI) and `RunUAT BuildCookRun` (Unreal)."

Sources: s1 [EB pick 5–6], [CR EB5–EB6]; s3 [EB §3.3], [CR EB3a]; s4 [A3 §1.3, §2.1], [AN §1.1], [CR AS3, SHOULD 6, MUST 7]; s5 [EB §2.1–2.6], [A3 §1.1–1.2], [FC2 #1–#9], [CR MUST 1–8]; s6 [BQ §2.5], [CR MUST 12].

---

## (b) Per-ticket decisions for DM-636..DM-660

"Replace" means exact new text; "Append" means add bullets at the end of the named section. Each `testCases` block is keyed by ticket.

### Tickets with no testCases
- **Acceptance tickets:** DM-636, DM-637, DM-638.
- **Investigations:** DM-645 and DM-654. Their decision record is the evidence.
- **Docs only:** DM-644 and DM-660.

### DM-636 (Sprint 1 acceptance): AMEND
- **Replace c2 with:** "`get_project` reports the engine, version and active on three fixtures:
  - a UE 5.8 folder (`Game/Fixture.uproject` with EngineAssociation 5.8);
  - a Unity folder (Assets/ + ProjectSettings/ProjectVersion.txt 6000.3.x);
  - a Godot folder (`project.godot` with a 4.x feature tag).

  On this repository it reports no detection. set_gamedev_skills Off then Auto round-trips in project.json. Command output goes in evidence."
- **Append c7:** "In the packaged app, a chat started in the UE fixture has the 'Unreal MCP' agent-surface line in its `## Video game project` section. A Godot fixture chat has the godot CLI line. File excerpts go in evidence."
- Sources: [EB pick 5–6], [CR EB5–EB6].

### DM-639 (vendor pack): AMEND (small)
- **Append to In scope:** "Make the sync script source-generic: `--source gamedev|unreal-vendor`, each source with its own copy filter, destination and `SOURCE.json`. DM-649 adds the second source. The script refuses when the resolved commit differs from `--commit`."
- The pin is confirmed correct and still the latest release: v2.0.0 → `2ee85183666929223cc8b1bdb53da5e7d3fb4804`, 80 `SKILL.md` files [FC1 #1–#3], [EB pick 4], [CR EB4].

```json
{"DM-639": [
 {"startingCondition": "Fixture upstream tree with router/, skills/, LICENSE, NOTICE, README.md, .github/ and docs/; fetch injected (no network).", "action": "Run scripts/sync-gamedev-skills.mjs --source gamedev --tag v2.0.0 --commit 2ee85183666929223cc8b1bdb53da5e7d3fb4804.", "expectedResult": "Destination holds exactly router/, skills/, LICENSE, NOTICE and SOURCE.json; SOURCE.json has repository, tag v2.0.0, that commit and syncedAt.", "verificationMethod": "Node/vitest test scripts/sync-gamedev-skills.test.mjs."},
 {"startingCondition": "Injected fetch resolves tag v2.0.0 to a different commit than --commit.", "action": "Run the sync script.", "expectedResult": "Exits non-zero naming both commits; destination unchanged.", "verificationMethod": "Sync script unit test asserting exit code and untouched folder."},
 {"startingCondition": "gamedevPackRoot inputs packaged (resourcesPath set) and development (appPath only); SOURCE.json missing in one case, malformed in another.", "action": "Call gamedevPackRoot and readPackSource.", "expectedResult": "Packaged → <resources>/gamedev-skills; development → <appPath>/resources/gamedev-skills; readPackSource returns null for missing and malformed.", "verificationMethod": "Unit test gamedevPack.test.ts."},
 {"startingCondition": "resources/gamedev-skills/ committed, containing .py and .go files.", "action": "Run npm run lint and npx vitest run.", "expectedResult": "Neither scans or reports files under resources/gamedev-skills/.", "verificationMethod": "Command output in evidence."}
]}
```

### DM-640 (detection, override, guidance text): AMEND
- **Append to In scope item 1 (Detection):** "Additions beyond the upstream table:
  - GameMaker `*.yyp` at the root (confidence `medium`).
  - Babylon.js (`@babylonjs/core` or `babylonjs`) and PlayCanvas (`playcanvas`) dependencies, confidence `low` like three.js.
  - These signals are secondhand. Each must be confirmed on a fixture built from the vendor's own template or docs before merge; drop any signal that cannot be confirmed.
  - Unreal `EngineAssociation` that is empty or not a dotted version (source builds): version `null`, label 'Unreal (source build)'.
  - Godot version from `config/features`.
  - Add `qa-evidence` to the skipped folders."
- **Append to In scope item 7 (Guidance text):**
  - "For the detected engine, add one **official agent surface** line from a static table in `src/core/gamedevGuidance.ts`:
    - Unreal: 'Unreal MCP (editor plugin, HTTP on loopback) and editor Python';
    - Unity: 'Unity CLI (`unity command`, `unity eval`, `unity build`, `unity test`)';
    - Godot: 'godot CLI (`--headless --import`, `--headless --check-only --script`, `--export-release`, `--write-movie`), GDScript LSP/DAP';
    - Bevy: 'Bevy Remote Protocol (`bevy_remote`; the game must add `RemotePlugin`)';
    - Defold: 'editor HTTP API (`/openapi.json`) and `bob`';
    - other engines: no line.
  - When the router has no skills for a detected engine (GameMaker, Babylon.js, PlayCanvas), say 'detected; no pack skills for this engine' instead of sending the agent to the router.
  - Guidance only; nothing is installed."
- **Append to Tests:** "Fixtures for `.yyp`, `@babylonjs/core`, `playcanvas`, an empty `EngineAssociation` and a Godot feature tag. Guidance surface lines for Unreal, Unity and Godot; none for pygame; the no-pack-skills text for GameMaker."
- Sources: [EB pick 5–6, §3.9, §3.12, §3.13, §4], [CR EB5, EB6, MUST 10].

```json
{"DM-640": [
 {"startingCondition": "Fake FsAdapter fixtures: Unity in UnityProject/ with ProjectVersion.txt m_EditorVersion 6000.3.2f1; Unreal Game/Fixture.uproject EngineAssociation \"5.8\"; Godot project.godot with config/features PackedStringArray(\"4.7\") next to a .csproj.", "action": "Call detectGameEngine on each root.", "expectedResult": "Unity 6000.3.2f1 (signal UnityProject/), Unreal 5.8, Godot 4.7 (wins over .csproj); read log shows no reads under Library, Content, Assets, Intermediate, node_modules, reference_corpus or qa-evidence.", "verificationMethod": "Unit test gameDetection.test.ts with a read-recording fake FS."},
 {"startingCondition": "Fixtures: package.json with only `three`; with `@babylonjs/core`; root Game.yyp; .uproject EngineAssociation \"{GUID}\"; Assets/ without ProjectSettings.", "action": "Call detectGameEngine.", "expectedResult": "three.js and Babylon.js → low; GameMaker → medium; Unreal → version null, label 'Unreal (source build)'; Assets/ alone → null.", "verificationMethod": "Unit test gameDetection.test.ts."},
 {"startingCondition": "Single-repository project and a folder of two repositories; one caller role lacking the project.gamedev capability.", "action": "set_gamedev_skills on, off, then auto (with repo in the folder case); then get_project.", "expectedResult": "On/Off stored in project.json (per repository when repo given); Auto removes the key; unknown repo refused; unauthorised role refused; get_project shows setting, detected and active.", "verificationMethod": "Unit test gamedevSkills.test.ts."},
 {"startingCondition": "gamedevGuidance inputs: nothing active; Unreal 5.8 active; Godot 4.7 active; GameMaker active.", "action": "Call gamedevGuidance.", "expectedResult": "null; Unreal names router path, Unreal MCP line and subordination sentence; Godot names the godot CLI line; GameMaker says 'detected; no pack skills for this engine'.", "verificationMethod": "Unit test gamedevGuidance.test.ts."}
]}
```

### DM-641 (chat instructions): KEEP text; add testCases

```json
{"DM-641": [
 {"startingCondition": "terminalInstructions called with gamedev Markdown ('## Video game project' + router path) for each provider kind (claude, codex, cursor, omp, autonomous, custom).", "action": "Build the instructions text.", "expectedResult": "Section appears exactly once, after the collaboration policy and before task-specific guidance, for every kind.", "verificationMethod": "Unit test extending terminalFiles.test.ts."},
 {"startingCondition": "terminalSessions rig: folder chat in a fixture Unity folder; folder chat in a non-game folder; project-less chat (reach set); Unity folder set Off.", "action": "Start each chat.", "expectedResult": "Only the Unity Auto chat's instructions file has the section.", "verificationMethod": "Unit test terminalSessions.gamedev.test.ts asserting file contents."},
 {"startingCondition": "Fixture Unity folder active; gamedevPackRoot points to a missing folder.", "action": "Start a chat.", "expectedResult": "Chat starts; section omitted; exactly one warning logged.", "verificationMethod": "Unit test asserting launch success, file contents and log calls."}
]}
```

### DM-642 (packets and role guides): KEEP text; add testCases

```json
{"DM-642": [
 {"startingCondition": "Fixture Unity project with a scratch epic and a ready ticket; gamedevPackRoot set.", "action": "claim_ticket.", "expectedResult": "Packet has gamedev.instructions naming Unity and the router path; pre-existing packet fields and hashes equal a non-gamedev baseline.", "verificationMethod": "Unit test extending execution.test.ts."},
 {"startingCondition": "Same project set Off; a non-game project; a folder of repositories where only repo B is Unreal and the ticket targets repo B.", "action": "claim_ticket in each.", "expectedResult": "Off and non-game packets have no gamedev; folder case names Unreal for repo B only.", "verificationMethod": "Unit test in execution.test.ts."},
 {"startingCondition": "Kanban card in a fixture Unreal folder.", "action": "Claim the card.", "expectedResult": "KanbanPacket carries gamedev.instructions naming Unreal.", "verificationMethod": "Unit test extending kanban.test.ts."},
 {"startingCondition": "orchestrator.md, worker.md, reviewer.md updated; SKILLS_VERSION bumped.", "action": "Run src/mcp/skills.test.ts.", "expectedResult": "Finds the phrases: orchestrator passes gamedev.instructions verbatim; workers and reviewers follow it.", "verificationMethod": "vitest src/mcp/skills.test.ts."}
]}
```

### DM-643 (folder card): AMEND (small)
- **Append to In scope:** "Below the detection line, show the engine's official surface name from the DM-640 table, e.g. 'Agent surface: godot CLI'. The connection hint 'Connection available: Unreal MCP' or 'Connection available: Unity CLI' appears only for those two engines, because they are the only connections this epic sets up."
- Sources: [EB pick 6], [CR EB6].

```json
{"DM-643": [
 {"startingCondition": "fakeDm returns Unity 6000.3.2f1 detected (Auto), pack SOURCE v2.0.0.", "action": "Render GamedevCard.", "expectedResult": "Shows 'Video game: Unity 6000.3.2f1 (ProjectSettings/ProjectVersion.txt)', 'Connection available: Unity CLI', 'gamedev skills v2.0.0', Auto selected.", "verificationMethod": "Component test GamedevCard.test.tsx."},
 {"startingCondition": "Card rendered for the Unity project.", "action": "Click Off.", "expectedResult": "set_gamedev_skills called with off; card re-renders with Off selected.", "verificationMethod": "Component test with fakeDm spy."},
 {"startingCondition": "Folder of repositories: A three.js (low), B Godot 4.7, C nothing.", "action": "Render the card.", "expectedResult": "A shows the low-confidence hint; B shows 'Agent surface: godot CLI' and no 'Connection available'; C shows 'Not detected'.", "verificationMethod": "Component test."}
]}
```

### DM-644 (docs): AMEND (small)
- **Append to In scope:** "Document the per-engine agent-surface table and the 'no pack skills' rule."
- Docs only, so no testCases.

### DM-637 (Sprint 2 acceptance): AMEND
- **Replace c1 with:** "docs/decisions/0007-skitarii-artis-toolchain.md exists with answers to every question in DM-645, and its recommendations match what the sprint's tickets implemented (reviewer cross-check noted in evidence)."
- **Replace c2 with:** "On the GPU machine, a Skitarii chat in the fresh UE project shows the Blender server and an HTTP Unreal MCP server (`http://127.0.0.1:<allocated port>/mcp`) in `/mcp list`. A Skitarii chat in this repository shows neither. No `.mcp.json` or Codex TOML appears in either project, and `git status` shows only the confirmed project-file edit. Captures go in evidence."
- **Replace c4 with:** "With Tripo enabled and a cap of 1, Artis generates one base mesh through the default-deny proxy, logged in ArtStaging/provenance.json with task_id, model and credits. The second billable or unknown-tool request is refused with the cap message and never reaches Tripo. Evidence attached."
- **Replace c5 with:** "In the fresh UE 5.8 and Unity 6.3 projects, the editor connection is set up from the card after the shown project-file edit:
  - UE: `ModelContextProtocol` + `AllToolsets`, editor started by 'Open Unreal for agents' with the start/port flags;
  - Unity: a detected Unity CLI ≥1.1.0, the person signed in, and `com.unity.pipeline`.

  Artis imports an FBX into /Game/ArtStaging and Assets/ArtStaging respectively. Window-scoped engine captures are attached."
- **Replace c6 with:** "End-to-end on the GPU machine:
  - Artis builds a character from a Tripo base (or a person-approved CC0 base) and Rigify-rigs it.
  - It attaches front, three-quarter and side renders, taken before export with mcp-for-blender's `look` tool.
  - The export's asset-gate report is attached."
- **Replace c7 with:** "The same character plays a retargeted CMU BVH walk cycle as an in-place loop in both engines, with no visible popping at the loop seam. The cleanup report shows a lower foot-slide metric after foot-lock. Window-scoped engine captures from NEW-2 are attached."
- **Replace c8 with:** "Optional: if a learned auto-rig was accepted (DM-652), a non-humanoid sample rigged by it deforms correctly in a Blender render (render attached). Otherwise this is noted as not delivered."
- **Append c10:** "The packaged extension contains the vendored Epic `unreal-mcp` skill (SOURCE.json with pinned commit, MIT LICENSE, no hook). A UE folder chat's guidance names its path."
- **Append c11:** "Every installed capability's launch environment carries its telemetry opt-out, and the disclosure lists what each tool sends (descriptor test output in evidence)."
- Keep c3 and c9.
- Sources: [EB §2.1–2.4], [A3 §1.1–1.3], [AN §1.1], [BQ §2.4], [FC2 #1–#3, #9], [CR MUST 1–8, EB3a].

### DM-645 (Artis toolchain investigation): AMEND
Investigation: no testCases; GO/NO-GO limits stay. **Replace** "Maximum 180 minutes of active investigation" **with** "Maximum 210 minutes of active investigation". The extra time covers Q10–Q12.
- **Replace Q2 with:**
  - "**mcp-for-blender.** Record the candidate pin `mcp-for-blender` 2.3.4 and pin what was actually run; 2.3.4 was published on 2026-11-28.
  - On Blender 5.2.x, confirm:
    - `uvx mcp-for-blender install-addon` with `BLENDERMCP_ADDONS_DIR` pointing at the app-owned Blender scripts folder installs the addon without touching the person's Blender;
    - the addon server auto-starts on 9876 (or `BLENDER_PORT`);
    - `DISABLE_TELEMETRY=true` stops telemetry;
    - with no `BLENDERMCP_*_API_KEY` set and the Sketchfab, Hyper3D, Hunyuan, Meshy and World Labs toggles off, only Poly Haven remains;
    - the `look` tool works, including `angles`.
  - Record whether its Poly Haven calls send a unique User-Agent.
  - Record whether Smart App Control blocks `mcp-for-blender.exe`, and whether `py -m blender_mcp` works as a fallback.
  - Record whether `BLENDER_MCP_SAFE_MODE=1` blocks the bpy helpers.
  - Optionally compare the Blender Lab official MCP (extension `mcp`, GPL-3.0-or-later, Blender ≥5.1). Its server is not on PyPI (git install), its entry point is also named `blender-mcp`, and its port 9876 is configurable in addon preferences. Ship one Blender MCP only."
- **Replace the first sentence of Q3 with:** "**Blender install.** Portable zip URL and SHA-256 for **Blender 5.2.x** (5.2.5 windows-x64 zip and `.sha256` published 2026-11-24). Record whether 5.2 is the LTS line."
- **Replace Q5 with:**
  - "**Tripo CLI.** Pin npm `tripo-cli` (0.11.4 at research time; MIT). It requires **Node ≥22.12.0**: record which Node the Capabilities runner provides.
  - Confirm `tripo mcp` (default 5-tool set) with env `TRIPO_API_KEY`, `TRIPO_REGION=ov`, `TRIPO_HOME=<per-chat dir>`, `TRIPO_NO_UPDATE_CHECK=1`, `TRIPO_ANALYTICS_ENABLED=0`.
  - Record:
    - which tools are read-only (the proxy allowlist);
    - that `task_id` identifies a generation, reconciled with `GET /v3/account/usage/history`;
    - model ids `P2-20260801` (with `quad=true`) and rig `v3.0-20260909` (the default rig model is older);
    - whether rig or retopo needs `--toolset full` (26 tools).
  - `tripo-mcp` (PyPI 0.1.2, alpha, idle since 2025-04) is not used."
- **Replace Q6 with:**
  - "**Unreal MCP (UE 5.8, Experimental).** Confirm:
    - enabling `ModelContextProtocol` **and** `AllToolsets` in the `.uproject` exposes tools;
    - `-ModelContextProtocolStartServer -ModelContextProtocolPort=<N>` starts the server without touching Editor Preferences;
    - Streamable HTTP/SSE at `http://127.0.0.1:<N>/mcp` is reachable from OMP through an HTTP overlay entry (tool search: `list_toolsets`, `describe_toolset`, `call_tool`).
  - Find a non-repository way to disable `ModelContextProtocol.EnableAnalytics`, for example a launch-argument ini override (the override itself is an inference). Writing `DefaultEngine.ini` is a repository write and is not allowed.
  - Record FBX import into `/Game/ArtStaging`.
  - **Name the window-scoped capture method** (an MCP tool, or a console command such as `HighResShot`, which is an inference).
  - Record behaviour when a server is already listening on port 8000; UE 5.9 auto-starts it.
  - Never run `GenerateClientConfig`."
- **Replace Q7 with:**
  - "**Unity CLI.** Detect only. Find an existing `unity` (Hub-installed), minimum 1.1.0. Confirm the command names with `unity --help`.
  - Record whether `unity pipeline install` needs `unity auth login`, which is a person-only sign-in.
  - Record what `unity pipeline install` writes to `Packages/manifest.json`. Record exactly which client skill folders it writes the `unity-pipeline` skill into, and whether that can be suppressed (this feeds D7).
  - Record the analytics opt-out env and `UNITY_NO_AGENT_HINTS`.
  - Record the `unity command`/`unity eval` steps that import a model and make a prefab from `Assets/ArtStaging/`.
  - Record whether `unity mcp --tools capture_game_view,capture_scene_view` works as a stdio overlay entry, and whether its whole-desktop fallback can be disabled.
  - Record the pinned `com.unity.pipeline` version."
- **Replace Q8 with:**
  - "**Learned auto-rig.** Record:
    - WSL2 + CUDA availability and the GPU's VRAM (`nvidia-smi`);
    - SkinTokens (MIT, at least 14 GB, Python ≥3.11, CUDA ≥12.1, flash-attn): one end-to-end run on a sample `.glb` if VRAM ≥14 GB;
    - UniRig (MIT, at least 8 GB) as the fallback;
    - weights size and licence;
    - Tripo Rigging v3.0 (`rig_type`, `spec`) as the hosted alternative (credits, under the cap)."
- **Replace Q9 text with:**
  - "**Capability engine fit.** Read the completed Capabilities epic's descriptor type and installer.
  - List the installer kinds this epic needs and flag any Capabilities lacks:
    - npm (Tripo CLI, Node ≥22.12);
    - archive with SHA-256 (Blender, AssetRipper, Ghidra);
    - uv tool from PyPI (mcp-for-blender);
    - **detect-only** (Unity CLI, existing Blender, engines);
    - WSL2 environment (DM-652).
  - Record kinds rejected for this epic: winget/MSIX, `irm | iex` scripts, Docker, uv-from-git.
  - List the additions needed for an optional `mcpServer` union: `{transport:'stdio', command, args, env}` | `{transport:'http', url, headers}`, with values from the secret store."
- **Append Q10:** "**Build entry points.** For DM-657, record the supported packaged-build commands:
  - `unity build --target StandaloneWindows64 --output-path …`
  - `RunUAT BuildCookRun -project=… -platform=Win64 -configuration=Development -build -cook -pak -stage`

  Also record each engine's verified pre-build hook location. The candidates are Unity `IPreprocessBuildWithReport` and a UAT/BuildGraph pre-step; both are unverified."
- **Append Q11:** "**Motion and asset licences for the runbook.**
  - CMU mocap: allows commercial use.
  - Mixamo Additional Terms §1: no AI/ML use.
  - Deny-list: SMPL, AMASS, LAFAN1, GVHMR, FlowHMR, HY-Motion, Kimodo-SMPLX, Hunyuan3D 2.1 (territory clause, which reaches output)."
- **Append Q12 (optional, 25-minute probe, no product follow-up in rev 4):** "**Kimodo.** Record:
  - the install route on the GPU machine (native venv, WSL2 or Docker; C++ extension build needs);
  - the pinned commit and model `Kimodo-SOMA-RP-v1.2`;
  - peak VRAM with `TEXT_ENCODER_DEVICE=cpu`, plus wall time and RAM;
  - the Hugging Face gate on Meta-Llama-3-8B-Instruct.

  Only run it if the person has accepted Meta's licence (D6)."
- **Replace acceptance c1 with:** "docs/decisions/0007-skitarii-artis-toolchain.md answers Q1–Q11 (and Q12 if run) with the command run and observed output, pins and checksums."
- **Replace c4 with:** "The learned auto-rig on WSL2 is recorded as working (one rigged sample, with VRAM) or not working (with the failing step)."
- Sources: [FC1 #4–#10, #16], [FC1-S 1–7], [FC2 #1–#13, #15–#16], [FC3], [EB §2.1–2.6, §3.1, §3.4], [A3 §1.1–1.6, §2.1], [BQ §2.1–2.5], [AN §1.2, §1.5], [CR EB1, EB2, AS1, AS2, AS5, AS6, AN2, MUST 1–5, 12, SHOULD 5, 7, COULD 1–2, §3.7].

### DM-646 (extension package, per-chat MCP): AMEND
- **Replace the In-scope sentence** "Capability descriptors gain an optional `mcpServer` spec (command, args, env from the secret store) in the Capabilities engine." **with:**
  - "Capability descriptors gain an optional `mcpServer` union: `{ transport: 'stdio', command, args, env }` or `{ transport: 'http', url, headers }`.
  - Env and header values resolve from the secret store.
  - URLs may carry a per-project, per-editor-instance port.
  - The per-chat overlay is the only place MCP configuration is written. Setup never runs a tool's own client-config generator (e.g. Unreal `GenerateClientConfig`)."
- **Append to In scope (no-writes guard):** "Capability setup and launch write only to:
  - the app-owned capability folder;
  - the per-chat directory;
  - the confirmed project-file edits.

  A test snapshots the repository and a fake HOME before and after setup."
- Sources: [EB §2.2–2.3], [CT §1b DM-646], [FC2 #3], [CR MUST 2, MUST 6, TC-H, TC-W].

```json
{"DM-646": [
 {"startingCondition": "OMP chat in an active Unity fixture folder with an enabled stdio capability; a non-game folder chat with the same capability.", "action": "Build terminalLaunchSpec argv and the overlay for each.", "expectedResult": "Both argv include -e <resources>/skitarii/extension (package directory); only the game-folder chat gets the overlay -e with the stdio server.", "verificationMethod": "Unit test extending terminalLaunchSpec.test.ts."},
 {"startingCondition": "Two descriptors: stdio (`tripo mcp` via proxy) and http (http://127.0.0.1:8123/mcp, header from the secret store).", "action": "Write the OMP overlay for a game-folder chat.", "expectedResult": "Overlay holds both entries in OMP's schema; header value resolved but absent from every tracked file; non-game folder gets no overlay.", "verificationMethod": "Overlay-writer unit test plus grep of written files for the secret (critic TC-H)."},
 {"startingCondition": "Fixture repo plus fake HOME; Unreal, Unity and Tripo capabilities enabled with stub binaries that record writes.", "action": "Run each setup and overlay build.", "expectedResult": "No file created or changed outside the capability folder, per-chat dir and confirmed .uproject/manifest.json edit; no .mcp.json; nothing under HOME/.claude, .codex, .tripo or .windows-mcp.", "verificationMethod": "Unit test snapshotting both trees before and after (critic TC-W)."},
 {"startingCondition": "Packaged and development layouts.", "action": "Call skitariiExtensionPath.", "expectedResult": "Returns the package directory, not index.ts, in both.", "verificationMethod": "Unit test ompSkitariiExtension.test.ts."}
]}
```

### DM-647 (Blender, uv, mcp-for-blender): AMEND
- **Replace the `mcp-for-blender` register bullet with:**
  - "`mcp-for-blender` (uv tool, pinned per the decision record):
    - Installs the server.
    - Installs and enables the addon via `install-addon` with `BLENDERMCP_ADDONS_DIR` set to the chosen Blender's app-owned or isolated scripts folder.
    - The addon server starts with Blender.
    - Declares a stdio `mcpServer` with env `DISABLE_TELEMETRY=true`.
  - **Never** passes any `BLENDERMCP_*_API_KEY`. Generator and library toggles other than Poly Haven stay off: this closes the DM-648 cap bypass and keeps the Sketchfab and Hyper3D non-goals.
  - Fallback launcher: `py -m blender_mcp` when Smart App Control blocks the unsigned `.exe`.
  - Exactly one Blender MCP per install."
- **Replace** "offer the portable install only when none is found" **with** "offer the portable **Blender 5.2.x** install (pinned zip + SHA-256) only when no supported Blender is found".
- **Append to In scope:**
  - "**Telemetry policy for every descriptor registered by this epic.** Each descriptor declares its opt-out env or argument and a disclosure line saying what the tool sends:
    - mcp-for-blender: `DISABLE_TELEMETRY`;
    - Tripo CLI: `TRIPO_ANALYTICS_ENABLED=0`;
    - Unity CLI: opt-out env;
    - Unreal MCP: analytics override from DM-645 Q6.
  - **Poly Haven API terms.** Requests carry a unique DM User-Agent, or the decision record shows the addon sends one. The card and `provenance.json` say assets came from Poly Haven."
- Sources: [A3 §1.2, §2.1], [FC1 #4–#5, #16], [FC2 #9–#10, #12], [CR AS2, MUST 4, 8, 9, TC-T, D9].

```json
{"DM-647": [
 {"startingCondition": "Archive descriptor for a fixture zip whose SHA-256 mismatches the pin; a second zip with ../escape.txt and a symlink pointing outside.", "action": "Run the archive installer.", "expectedResult": "Mismatch refused before extraction; escaping entry and symlink refused; nothing written outside the capability folder.", "verificationMethod": "Archive installer unit test."},
 {"startingCondition": "uv-tool descriptor for mcp-for-blender pinned to the recorded version, stub uv.", "action": "Install and build the launch env.", "expectedResult": "Stub uv gets `tool install mcp-for-blender==<pin>` with an isolated tool dir; env has DISABLE_TELEMETRY=true and no BLENDERMCP_*_API_KEY.", "verificationMethod": "Registration unit test on argv and env."},
 {"startingCondition": "Every descriptor registered by this epic (mcp-for-blender, tripo-cli, unity-cli, unreal-mcp).", "action": "Build each launch env/argv and disclosure.", "expectedResult": "Each sets its documented telemetry opt-out; each disclosure lists what is sent.", "verificationMethod": "Descriptor unit test (critic TC-T)."},
 {"startingCondition": "Probe finds an existing Blender 5.2; isolated managed-process test.", "action": "Run setup, then 'Open Blender for Artis', then Stop.", "expectedResult": "No portable download offered; addon installed via BLENDERMCP_ADDONS_DIR; Blender starts with the socket listening; Stop ends only the owned process.", "verificationMethod": "Registration and managed-process tests; native proof at sprint acceptance."}
]}
```

### DM-648 (Tripo): AMEND (replace the MCP package)
- **Retitle:** "Register Tripo CLI as a per-folder paid generation capability with a stored key and a per-chat cap enforced by an app-owned proxy"
- **Replace In scope with:**
  - "Register `tripo-cli` (npm, pinned; Node ≥22.12.0) instead of `tripo-mcp`. Its stdio `mcpServer` runs an **app-owned MCP proxy** in front of `tripo mcp` (the default 5-tool set, unless the decision record shows rig or retopo needs `--toolset full`). Env: `TRIPO_API_KEY` from the secret store, `TRIPO_REGION=ov`, `TRIPO_HOME=<per-chat dir>`, `TRIPO_NO_UPDATE_CHECK=1`, `TRIPO_ANALYTICS_ENABLED=0`.
  - The capability is off until the person enables it for a folder and enters the key.
  - The proxy is **default-deny**:
    - read-only tools on the recorded allowlist pass uncounted;
    - every other tool, including unknown ones, counts against the per-chat cap (default 5);
    - path arguments outside `ArtStaging/` are refused;
    - at the cap the agent gets a readable refusal and nothing reaches Tripo.
  - Each generation records `task_id`, model id and credits in `ArtStaging/provenance.json`.
  - The skill pins `P2-20260801` (`quad=true`) and, for rigging, `v3.0-20260909`.
  - Generic naming ('paid generation API: key, per-chat cap, credit disclosure') so the sibling epic reuses it.
  - Disclosure: generations spend Tripo credits (shown in USD from 2026-12-01)."
- **Delete** the rev-3 alternative "the per-chat MCP overlay passes the remaining budget". No server honours a budget field.
- **Replace c2 with:** "The proxy refuses a billable or unknown tool after the cap with a readable message, and the refused call never reaches the backend (test). Manual evidence: one real generation on the GPU machine."
- Sources: [A3 §1.1, §1.4, §2.1], [FC1 #6], [FC2 #8, #21], [CT §1b DM-648], [CR AS1, MUST 3, TC-P].

```json
{"DM-648": [
 {"startingCondition": "Cap = 1; stub `tripo mcp` lists 5 tools plus one unknown tool; proxy in front.", "action": "Call the unknown tool, then a billable tool.", "expectedResult": "Unknown tool forwarded and counted; billable call refused with a readable cap message; stub records one call.", "verificationMethod": "Proxy unit test (critic TC-P)."},
 {"startingCondition": "Cap = 1, nothing used yet.", "action": "Call an allowlisted read-only tool (task status), then a tool whose image path is outside ArtStaging/.", "expectedResult": "Read-only call forwarded uncounted; out-of-staging path refused before forwarding.", "verificationMethod": "Proxy unit test."},
 {"startingCondition": "Previous chat in the folder hit its cap.", "action": "New chat calls a billable tool.", "expectedResult": "Forwarded (counter per chat starts at zero).", "verificationMethod": "Proxy unit test."},
 {"startingCondition": "Key entered through the card; overlay written for a game-folder chat.", "action": "Scan overlay, instructions file and repository.", "expectedResult": "Env has TRIPO_ANALYTICS_ENABLED=0 and TRIPO_HOME under the per-chat dir; key resolved via the secret store; key absent from tracked files and the instructions file.", "verificationMethod": "Launch-spec test plus file grep."}
]}
```

### DM-649 (official editor connections + Epic skill): AMEND
- **Retitle:** "Set up the official Unreal MCP and Unity CLI connections per project after confirmation, with Epic's unreal-mcp skill"
- **Replace the first In-scope bullet with:**
  - "**Unreal MCP (UE 5.8+, Experimental).**
    - After the person confirms the exact edit, enable **both** `ModelContextProtocol` and `AllToolsets` in the `.uproject` `Plugins` array.
    - A new managed-process action 'Open Unreal for agents' starts the editor with `-ModelContextProtocolStartServer -ModelContextProtocolPort=<allocated per project and instance>` and the non-repository analytics override recorded in DM-645 Q6. It never writes Editor Preferences.
    - Handle an already-running server on the default port 8000 (UE 5.9 behaviour).
    - Declare an HTTP `mcpServer` (`http://127.0.0.1:<port>/mcp`).
    - Never run `GenerateClientConfig`.
  - **Unity CLI.**
    - Detect only: an existing `unity` ≥1.1.0, Hub-installed. When missing, the card says how to install it through Unity Hub. There is no app download.
    - `unity auth login` is a person-only step shown on the card.
    - After confirmation, run `unity pipeline install` per project (`com.unity.pipeline` into `Packages/manifest.json`). Handle its client-skill writes per D7 and DM-645 Q7.
    - Declare a stdio `mcpServer` `unity mcp --tools capture_game_view,capture_scene_view` with the analytics opt-out env, for capture only. Actions use `unity command`/`unity eval`."
- **Append to In scope:**
  - "**Epic `unreal-mcp` skill.** Add source `unreal-vendor` to the DM-639 sync script:
    - pin `EpicGames/unreal-engine-skills-for-claude-code-plugin` (MIT) by commit;
    - copy only `skills/unreal-mcp/` plus LICENSE into `resources/gamedev-vendor-skills/unreal/`, with `SOURCE.json`;
    - never copy the bash SessionStart hook or the plugin manifests.
  - **A reviewer reads the skill's setup text.** A DM override note, placed before the skill path in guidance, supersedes any instruction to run `GenerateClientConfig`, edit Editor Preferences or use `--dangerously-skip-permissions`.
  - Add an `extraResources` entry `gamedev-vendor-skills`.
  - `gamedevGuidance` names the skill's path in Unreal folders and states Epic's warning that `execute_tool_script` runs arbitrary Python in the editor.
  - Add an MIT section to THIRD_PARTY_NOTICES."
- **Append to Tests:**
  - both plugins added once;
  - launch argv carries the start/port flags;
  - no Editor Preference file and no `.mcp.json` are written;
  - the Unity probe is detect-only;
  - the vendor-skill sync filter and the guidance path.
- **Replace c1 with:** "In a fresh UE 5.8 project the person confirms the shown edit (both plugins). An agent reaches the editor through the HTTP Unreal MCP entry. Evidence: `list_toolsets` output and one editor query captured on the GPU machine."
- **Append c4:** "`resources/gamedev-vendor-skills/unreal/` holds exactly `unreal-mcp/`, LICENSE and SOURCE.json with the pinned commit and no hook. Unreal guidance names it; Unity guidance does not (tests)."
- Sources: [EB §1 pick 1–3, §2.1–2.6, §3.3, NEW ticket C], [FC1 #7–#8], [FC1-S 1–2], [FC2 #1–#7], [BQ §2.1–2.3], [CR EB1, EB2, EB3a, MUST 1, 5].

```json
{"DM-649": [
 {"startingCondition": ".uproject fixtures: one without Plugins, one with unrelated plugins.", "action": "Apply the Unreal MCP setup, then Revert.", "expectedResult": "ModelContextProtocol and AllToolsets each added once (Enabled true); other JSON unchanged; Revert restores the original bytes.", "verificationMethod": "Unit test with byte comparison."},
 {"startingCondition": "Unreal capability enabled; allocated port 8123; fixture HOME and repo.", "action": "Build the 'Open Unreal for agents' launch spec and the overlay.", "expectedResult": "argv has -ModelContextProtocolStartServer -ModelContextProtocolPort=8123; overlay {transport:'http', url:'http://127.0.0.1:8123/mcp'}; no Editor Preferences, DefaultEngine.ini or .mcp.json written.", "verificationMethod": "Launch-spec and overlay unit tests with tree snapshot."},
 {"startingCondition": "Packages/manifest.json fixture; Unity CLI probe mocked present (1.1.0) in one case and absent in another.", "action": "Run Unity setup, then Revert.", "expectedResult": "Present: com.unity.pipeline added once, Revert restores bytes, overlay runs `unity mcp --tools capture_game_view,capture_scene_view`. Absent: card says install via Unity Hub; no download attempted.", "verificationMethod": "Unit tests with mocked probe asserting no network call."},
 {"startingCondition": "Fixture of the Epic repo with skills/unreal-mcp/, skills/create-toolset/, hooks/, .claude-plugin/ and LICENSE.", "action": "Run sync --source unreal-vendor --commit <sha>, then gamedevGuidance for Unreal and Unity folders.", "expectedResult": "Only unreal-mcp/, LICENSE and SOURCE.json copied; Unreal guidance names the skill path, the override note and the execute_tool_script warning; Unity guidance names no vendor path.", "verificationMethod": "Sync script and gamedevGuidance unit tests."}
]}
```

### DM-650 (agent + modelling/rigging/sourcing skills): AMEND
- **Append to `artis-blender-pipeline` scope:**
  - "Self-check uses mcp-for-blender's `look` tool (`angles` multi-view; `frames` for animation strips), falling back to a camera render.
  - Every export goes through `artis-asset-gate` (NEW-1) before import.
  - Engine captures come from `artis-engine-capture` (NEW-2).
  - Vision-model verdicts on renders are advisory, never the gate."
- **Replace the `artis-asset-sourcing` bullet with:**
  - "`skills/artis-asset-sourcing/SKILL.md`:
    - **Poly Haven** (CC0) for props, textures and HDRIs. Tell the user the asset came from Poly Haven.
    - **Tripo** for characters and generated bases, within the cap.
    - **If the person approves D3:** ambientCG (CC0, API; check its terms for User-Agent and attribution duties) and person-supplied Kenney or Quaternius downloads. The agent fetches neither; record each Quaternius kit's licence, CC0 or QAL.
  - **One licence policy.** Every imported or generated asset is logged to `ArtStaging/provenance.json` with `source`, URL or generation id, `licence`, date, and for generated assets `generator`, `model` and `weightsLicence`, following the pack's `create-game-assets/references/provenance.md`.
  - The skill refuses sources on the runbook deny-list: non-commercial weights or terms, and territory-restricted licences such as Hunyuan3D 2.1."
- **Append to the rigging skill:** "Optional note: for UE-skeleton targets, the UE IK Retargeter Python batch (`IKRetargetBatchOperation`) is reachable through the official connection. The bpy retarget stays the gate."
- Sources: [A3 §1.2–1.3, §2.1, §3.5], [CT §1b DM-650, §2a 2], [AN §1 pick 5], [FC1 #16], [FC2 #9, #15], [CR AS2, AS8, CT10, AN5, AN-G, BQ19, SHOULD 4].

```json
{"DM-650": [
 {"startingCondition": "Shipped agents/*.md and skills/*/SKILL.md in resources/skitarii/extension.", "action": "Run the frontmatter vitest.", "expectedResult": "Every file has name and description; names unique; autoloadSkills (incl. artis-asset-gate, artis-engine-capture) exist; referenced scripts exist.", "verificationMethod": "vitest frontmatter test."},
 {"startingCondition": "Pure preset helper module.", "action": "python -m unittest on preset tables.", "expectedResult": "Unity: -Z forward, Y up, FBX units scale, leaf bones off; Unreal: X forward, Z up, centimetre scale per decision record, leaf bones off, smoothing faces.", "verificationMethod": "Python unittest output in evidence."},
 {"startingCondition": "Provenance helper given (a) a Poly Haven asset, (b) a Tripo generation, (c) an asset with weightsLicence CC-BY-NC-4.0, (d) a Hunyuan3D 2.1 output.", "action": "Record each.", "expectedResult": "(a) licence CC0, source Poly Haven; (b) task_id and model P2-20260801; (c) and (d) refused with a licence message, nothing recorded.", "verificationMethod": "Python unittest on the helper."},
 {"startingCondition": "Skitarii chat in a game folder on the GPU machine.", "action": "List task agents.", "expectedResult": "skitarii-artis listed with its autoloaded skills.", "verificationMethod": "Captured agent list in evidence."}
]}
```

### DM-651 (retarget + cleanup): AMEND
- **Append to `artis-anim-cleanup` scope:**
  - "**Foot contacts and foot-lock.**
    - A foot or toe is in contact when its height and its horizontal speed are both under thresholds, smoothed with a minimum run length. This is a pure-Python helper.
    - During each contact run, pin the IK target to the mean contact position and solve with the Rigify leg IK, blending over 2–4 frames.
    - When the source supplies contact labels, use them instead.
  - Report the foot-slide metric (mm per contact frame) before and after, in the mapping report."
- **Append to Context:** "Licences: CMU mocap is free for all uses, including commercial products. Mixamo Additional Terms §1 forbid using Mixamo content or output for AI/ML. Mixamo clips are retarget input only."
- **Append c4:** "Foot-lock reduces drift inside planted windows to ≤2 mm on a synthetic curve, and lowers the foot-slide metric on the bundled CMU walk (unittest plus smoke)."
- Sources: [AN §1.1, §1.5, §2a 1], [A3 §2.1], [FC2 #16], [CR AN1, SHOULD 1].

```json
{"DM-651": [
 {"startingCondition": "Bone-name fixtures: Mixamo (mixamorig:Spine1), CMU BVH, Unreal mannequin (pelvis, spine_01), Biped (Bip01_Spine1), one ambiguous and one unknown bone.", "action": "Run the pure bone matcher.", "expectedResult": "Required canonical bones mapped; ambiguous name resolved by hierarchy; unknown bone listed as unmapped.", "verificationMethod": "Python unittest (no bpy)."},
 {"startingCondition": "Synthetic rotation curves whose last 4 frames differ from frame 0; a curve with marked anticipation/impact keys.", "action": "Run loop-seam blend and decimation (error 0.001).", "expectedResult": "First and last frames match within tolerance; marked keys preserved.", "verificationMethod": "Python unittest."},
 {"startingCondition": "Synthetic foot curve with 3 cm drift in a 20-frame planted window plus a swing phase above thresholds.", "action": "Run contact detection and foot-lock math.", "expectedResult": "Window detected within ±1 frame; drift ≤2 mm after lock; no contact in the swing phase.", "verificationMethod": "Python unittest."},
 {"startingCondition": "GPU machine; bundled tiny CMU BVH and a Rigify rig.", "action": "Run tests/smoke_retarget.py headless.", "expectedResult": "Expected bone count and frame range, no NaN rotations, lower foot-slide metric after cleanup, in-place and root-motion variants written.", "verificationMethod": "Smoke output in evidence."}
]}
```

### DM-652 (optional auto-rig): AMEND (subject to D4)
- **Retitle:** "Register an optional learned or hosted auto-rig for non-humanoids (SkinTokens or UniRig through WSL2, or Tripo hosted rigging)"
- **Replace Context with:**
  - "Optional by the person's decision. Rigify stays the required path.
  - UniRig's upstream names **SkinTokens** as its successor: MIT, needs at least 14 GB VRAM.
  - UniRig itself is MIT and needs at least 8 GB. Its full checkpoints are still 'planned'.
  - Both need flash-attn/spconv-class builds. WSL2 is the realistic Windows route, but that is an inference; upstream does not document it.
  - Tripo Rigging v3.0 (`rig_type` for non-humanoids) needs no WSL2. It spends credits under the DM-648 cap, uploads the mesh, and emits a non-Rigify skeleton.
  - The backend follows DM-645 Q8 and D4."
- **Replace** `unirig-rig <in.glb> <out.fbx>` **with** `autorig <in.glb> <out.fbx>` (backend recorded in the capability).
- Sources: [A3 §1.4, §1.6, §3.2], [FC1 #9–#10], [FC1-S 3], [FC2 #11], [CR AS6, D3].

```json
{"DM-652": [
 {"startingCondition": "Windows paths with spaces and non-ASCII characters (C:\\Users\\Ana Ö\\in.glb).", "action": "Run the autorig path converter and argument builder.", "expectedResult": "Correct /mnt/c/... paths, safely quoted for wsl.exe.", "verificationMethod": "Unit test."},
 {"startingCondition": "Probe: WSL2 absent (mocked); WSL2 present with nvidia-smi reporting 12 GB and backend SkinTokens.", "action": "Run the capability probe.", "expectedResult": "First: 'unavailable: WSL2 not found' without error. Second: SkinTokens unsupported (<14 GB); UniRig or Tripo hosted offered as configured.", "verificationMethod": "Unit test with mocked commands."},
 {"startingCondition": "GPU machine, capability set up per decision record.", "action": "autorig a sample non-humanoid .glb and import into Blender.", "expectedResult": "Skeleton and weights present; deformation render correct.", "verificationMethod": "Render attached."}
]}
```

### DM-653 (routing + runbook): AMEND (small)
- **Append to runbook scope:**
  - "The no-writes rule and its exceptions.
  - Telemetry opt-outs per tool.
  - The Unity sign-in step.
  - Unreal 'Open Unreal for agents' and port allocation.
  - Unauthenticated loopback control planes: Unreal MCP (`execute_tool_script`), the Blender socket and Unity Pipeline HTTP. Start them on demand, stop them with the managed process.
  - The licence policy and deny-list (CMU OK; Mixamo no AI/ML; SMPL, AMASS, LAFAN1, GVHMR, FlowHMR, HY-Motion, Hunyuan3D 2.1).
  - Vision-model review is advisory."
- Sources: [AN §1.5], [A3 §1.2], [EB §3.1, §3.4], [FC2 #15–#16], [CR §5.5, SHOULD 4, BQ19].

```json
{"DM-653": [
 {"startingCondition": "orchestrator.md and planner.md with the routing text; SKILLS_VERSION bumped.", "action": "Run src/mcp/skills.test.ts.", "expectedResult": "Finds: in OMP, 3d-art tickets spawn skitarii-artis with the packet incl. gamedev; other hosts say Artis is OMP-only; planner tags 3D tickets 3d-art and asks for turnaround screenshots.", "verificationMethod": "vitest src/mcp/skills.test.ts."},
 {"startingCondition": "OMP orchestrator run on a scratch epic with one 3d-art ticket (GPU machine).", "action": "Let the orchestrator dispatch.", "expectedResult": "It spawns skitarii-artis for that ticket.", "verificationMethod": "Transcript excerpt in evidence (DM-637 c9)."}
]}
```

### DM-638 (Sprint 3 acceptance): AMEND (small)
- **Replace c2 with:** "On the GPU machine REA and AssetRipper install from the app. AssetRipper's headless local server starts bound to 127.0.0.1. A Skitarii chat in the game folder lists REA tools. Captures attached."
- **Append to c4:** "The supported builds are `unity build` and `RunUAT BuildCookRun`, at the hook locations recorded in DM-645 Q10 and DM-654."
- Sources: [FC1 #12], [BQ §2.5], [CR MUST 11–12].

### DM-654 (harvest investigation): AMEND
Investigation, so no testCases.
- **Replace Q2 with:** "**AssetRipper.** Pin the release (2.0.0, 2026-08-24, at research time; GPL-3.0). Its headless mode is a local web/API server that exposes MCP tools and opens no browser. It is not a one-shot CLI: issue #2400 asks for one and is still open. Record:
  - how to launch it bound to 127.0.0.1;
  - how to load a Unity title's `*_Data` folder and export AnimationClips and Avatars through its HTTP API or MCP tools;
  - the output layout."
- **Append to Q1:** "Record which native backend works on Windows (Ghidra, IDA or Kuna). Decline REA's offer to install Hopper. REA's GitHub star count is not a quality signal."
- **Append to Q3:** "Pin CUE4Parse by commit (Apache-2.0)."
- **Append Q5:** "Confirm the quarantine hook locations from DM-645 Q10 on the isolated fixtures."
- Sources: [FC1 #11, #12, #14], [CR MUST 11].

### DM-655 (REA + AssetRipper capabilities): AMEND
- **Replace the `assetripper` bullet with:** "`assetripper` (archive source, pinned release) is a **managed process**: the headless local server, bound to 127.0.0.1.
  - If the decision record shows MCP works, its endpoint is declared as an HTTP `mcpServer`. Otherwise a small app-owned script drives it over HTTP.
  - GPL-3.0: it is downloaded from upstream on confirmation and run as a separate process, never redistributed or linked. The disclosure says so."
- Sources: [FC1 #12], [FC1-S 4], [CR MUST 11].

```json
{"DM-655": [
 {"startingCondition": "rea registration (npm) pinned per decision record.", "action": "Build its descriptor and overlay entry.", "expectedResult": "Pinned npm version; stdio mcpServer; Ghidra/Java pinned with checksum; Hopper install not offered on Windows.", "verificationMethod": "Registration unit test."},
 {"startingCondition": "assetripper registration pinned to the recorded release.", "action": "Build the managed-process launch spec.", "expectedResult": "Archive with SHA-256; headless mode bound to 127.0.0.1; disclosure says upstream download, GPL-3.0, not redistributed.", "verificationMethod": "Registration unit test."},
 {"startingCondition": "GPU machine, game folder, both enabled.", "action": "Start a Skitarii chat; /mcp list.", "expectedResult": "REA tools listed; AssetRipper reachable on loopback only.", "verificationMethod": "Captures in evidence."}
]}
```

### DM-656 (ue-anim-extract CLI): AMEND (small)
- **Replace the licence bullet with:** "Apache-2.0 notices (LICENSE and any NOTICE) for CUE4Parse and CUE4Parse-Conversion, pinned by commit, go in `THIRD_PARTY_NOTICES.md` when the binary is redistributed."
- Source: [FC1 #14].

```json
{"DM-656": [
 {"startingCondition": "Argument sets: `list <dir>`, `list <dir> --aes-key-file k.txt`, `export <dir> a b --out o --format psa`, invalid `--format fbx`.", "action": "Parse arguments.", "expectedResult": "First three parse to the expected options; invalid format rejected with usage and non-zero exit.", "verificationMethod": "dotnet test."},
 {"startingCondition": "Stub provider with one USkeleton and two UAnimSequence entries.", "action": "Run list.", "expectedResult": "JSON array of skeleton and sequence paths in the documented shape.", "verificationMethod": "dotnet test."},
 {"startingCondition": "Person's owned UE title on the GPU machine (key file supplied by the person if needed).", "action": "list, then export one sequence into reference_corpus/.", "expectedResult": "glTF or psa clip written; no key discovery attempted.", "verificationMethod": "Command output and file listing in evidence."}
]}
```

### DM-657 (corpus quarantine): AMEND
- **Replace the first sentence of "Supported game-build enforcement" with:** "Use the same corpus checker before packaging in the supported builds, at the hook locations verified in DM-645 Q10 and DM-654 (candidates `IPreprocessBuildWithReport` and a UAT/BuildGraph pre-step, both unverified):
  - Unity 6.3: `unity build --target StandaloneWindows64 --output-path …` (or `--profile`);
  - UE 5.8: `RunUAT BuildCookRun -project=… -platform=Win64 -configuration=Development -build -cook -pak -stage`."
- **Append to In scope:** "Add `qa-evidence/` to the default skip list of `check`."
- Sources: [BQ §1 rank 1–2, §2.5], [CR BQ1, BQ2, MUST 12].

```json
{"DM-657": [
 {"startingCondition": "Fixture repo whose .gitignore lacks reference_corpus/.", "action": "Run corpus.mjs init twice.", "expectedResult": "reference_corpus/ created; exactly one reference_corpus/ line in .gitignore.", "verificationMethod": "vitest."},
 {"startingCondition": "Manifest with an original and a derived entry; derived file copied to Assets/Anim/x.fbx; otherwise clean fixture.", "action": "Run corpus.mjs check on contaminated and clean trees.", "expectedResult": "Contaminated: non-zero exit naming Assets/Anim/x.fbx; clean: exit 0.", "verificationMethod": "vitest."},
 {"startingCondition": "Artis export helper with a contaminated Content/ tree.", "action": "Run the export step.", "expectedResult": "Stops before writing, naming the path.", "verificationMethod": "Unit test on the helper's check call."},
 {"startingCondition": "Isolated Unity 6.3 and UE 5.8 fixtures on the GPU machine.", "action": "Run unity build and RunUAT BuildCookRun clean, contaminated, then after removal.", "expectedResult": "Clean succeeds; contaminated fails before packaging naming the path; removal restores success.", "verificationMethod": "Native build logs and exit codes in evidence."}
]}
```

### DM-658 (harvest skill): AMEND (small)
- **Replace** "AssetRipper for Unity" **with** "AssetRipper for Unity (driven through its local headless server's HTTP/MCP API per the decision record)".
- **Append:** "For UE-harvested clips on UE-skeleton targets, the UE IK Retargeter Python path is an optional alternative through the official connection. `artis-rig-retarget` remains the default."
- Sources: [FC1 #12], [CR AN5].

```json
{"DM-658": [
 {"startingCondition": "artis-anim-harvest SKILL.md and scripts added.", "action": "Run the frontmatter vitest.", "expectedResult": "New skill parsed; every referenced script exists.", "verificationMethod": "vitest frontmatter test."},
 {"startingCondition": "GPU machine; person's owned Unity and Unreal titles.", "action": "Follow the skill to extract one clip each and retarget onto a Rigify rig.", "expectedResult": "Two clips in reference_corpus/ with manifest entries and a retargeted turnaround render.", "verificationMethod": "Manifest excerpt and renders in evidence."}
]}
```

### DM-659 (combat timing): KEEP text; add testCases

```json
{"DM-659": [
 {"startingCondition": "Complete example move JSON with valid wind-up/active/recovery, transitions and foot-lock intervals.", "action": "Run validate.mjs against frame-data.schema.json.", "expectedResult": "Valid; exit 0.", "verificationMethod": "vitest."},
 {"startingCondition": "Example with overlapping active/recovery ranges; another with a negative frame.", "action": "Run validate.mjs.", "expectedResult": "Each rejected naming the field; non-zero exit.", "verificationMethod": "vitest asserting exit codes and messages."},
 {"startingCondition": "GPU machine; person's owned game.", "action": "Artis writes reference_corpus/timing/<move>.json for a chosen attack.", "expectedResult": "Validates; every value cites an address or asset path.", "verificationMethod": "File and validator output in evidence."}
]}
```

### DM-660 (harvest runbook): KEEP (docs only, no testCases)
- **Append to In scope:** "State that AssetRipper runs as a local headless server, not a CLI. Link the DM-653 licence policy."

---

## (c) New tickets (Sprint 2 only; two tickets)

### NEW-1 (Sprint 2, not optional): Validate and budget-check every Artis export before engine import (asset gate)
- **Context:** Rev 3 states export invariants but never machine-checks the asset itself. Two pinned tools close that gap [A3 §1.3, §3.3]:
  - Khronos glTF-Validator: Apache-2.0, `2.0.0-dev.3.10`, a prerelease, so pin it by SHA-256. Khronos may also publish an npm build; that is an inference to check, and it would avoid the archive kind.
  - glTF Transform CLI: `@gltf-transform/cli` 4.5.1, MIT.

  Engines import **FBX**. The gate validates the **GLB twin** exported from the same Blender scene, so it is a proxy check, and the acceptance text says so. LOD generation is dropped: gltfpack LODs are GLB and never reach the FBX import, and Unreal uses Nanite instead [CR AS3].
- **In scope:**
  - Register `gltf-transform` (npm) and `gltf_validator` (archive + SHA-256, or npm if one exists) as capabilities.
  - Add skill `artis-asset-gate` to the Skitarii extension. Every GLB twin of an export, and every received GLB (Tripo, Poly Haven), goes through:
    1. the validator: fail on errors; the report is saved next to the asset;
    2. `gltf-transform inspect --format json`: triangle, texture, material, skin and animation counts recorded in `provenance.json`;
    3. a per-engine budget report: triangles, texture size and bone count against defaults in the skill. Over budget is a warning that the reviewer sees, not a block.
  - For UE 5.8 targets, add an import note enabling Nanite for static and skeletal meshes.
- **Out of scope:** LOD generation, texture compression, FBX validation (no open validator found), paid tools.
- **Source locations:**
  - `resources/skitarii/extension/skills/` (the DM-646 package);
  - the capability engine (Capabilities epic, located as in DM-647);
  - `artis-blender-pipeline/SKILL.md`.
- **Tests:** below.
- **Acceptance:**
  - c1: An invalid GLB is stopped with the validator's error code, and nothing reaches ArtStaging (test).
  - c2: A valid fixture's inspect counts and budget report land in provenance (test).
  - c3: An Unreal target gets the Nanite note (test).
  - c4: On the GPU machine, the DM-637 character's gate report is attached, stating that the GLB twin was validated.

```json
{"NEW-1": [
 {"startingCondition": "Bundled invalid GLB fixture (bad accessor); pinned gltf_validator.", "action": "Run the asset gate.", "expectedResult": "Fails naming the validator error code; report saved; nothing copied to ArtStaging.", "verificationMethod": "Integration test with the pinned validator."},
 {"startingCondition": "Valid 120k-triangle GLB fixture; Unity target; triangle budget 30k.", "action": "Run the asset gate.", "expectedResult": "Passes validation; provenance gets inspect counts (120k triangles) and an over-budget warning; asset still copied.", "verificationMethod": "Test reading provenance.json and the inspect JSON."},
 {"startingCondition": "Same fixture; Unreal 5.8 target.", "action": "Run the asset gate.", "expectedResult": "Import instructions set Nanite on; no LOD files produced.", "verificationMethod": "Test on generated import instructions and output listing."},
 {"startingCondition": "Any gated asset.", "action": "Validate provenance.json.", "expectedResult": "Entry has validator version, report path, triangle and texture counts and 'validated: GLB twin'.", "verificationMethod": "JSON schema test."}
]}
```

### NEW-2 (Sprint 2, not optional): Window-scoped engine and Blender capture for evidence
- **Context:** DM-637 c5 and c7 require engine screenshots or captures, and no ticket produces them [BQ §2.4], [CR MUST 7, BQ3]. Evidence leaves the machine through `add_attachment` and PRs. Unity's `capture_game_view` falls back to "an OS-level screenshot of the entire desktop" when the Editor's main thread does not respond. That fallback would publish the person's screen, so every capture must be window-scoped and engine-native.
- **In scope:** skill `artis-engine-capture` plus a small app-owned wrapper script, using these sources:
  - Blender: `look` (mcp-for-blender).
  - Unity: `capture_game_view` / `capture_scene_view` through the `unity mcp --tools` entry from DM-649. When the decision record shows the desktop fallback cannot be disabled, the wrapper rejects any capture whose result is not the Editor window: the main thread did not answer, or the image dimensions do not match the Editor view.
  - Unreal: the window-scoped method named in DM-645 Q6.

  Captures are saved under `ArtStaging/captures/<run>/` with a small `manifest.json` (source, tool, timestamp, window), and the skill attaches them as evidence. No OS-wide capture tools: no Windows-MCP, ffmpeg gdigrab/ddagrab or desktop screenshots.
- **Dispatch gate:** not before DM-645 Q6 names the Unreal capture method [CR §3.7].
- **Out of scope:** packaged-build launch, input replay, video, visual diff (Game QA sibling).
- **Source locations:** `resources/skitarii/extension/skills/`; the DM-649 Unity overlay entry; `docs/decisions/0007-skitarii-artis-toolchain.md`.
- **Acceptance:**
  - c1: A main-thread-unresponsive Unity capture fails with a readable error, and no image is written (test).
  - c2: The manifest lists source and window for every capture (test).
  - c3: On the GPU machine, the Unity and Unreal captures attached for DM-637 c5/c7 show only the editor window (reviewer-inspected).

```json
{"NEW-2": [
 {"startingCondition": "Unity capture backend stubbed to report 'main thread unresponsive' (desktop fallback path).", "action": "Call the capture wrapper.", "expectedResult": "Fails with a readable error; no image written or attached.", "verificationMethod": "Unit test on the wrapper (critic TC-C)."},
 {"startingCondition": "Stub Unity backend returning an image whose size differs from the reported Editor view size.", "action": "Call the capture wrapper.", "expectedResult": "Rejected as not window-scoped; nothing written.", "verificationMethod": "Unit test."},
 {"startingCondition": "Stub Blender look and Unity capture both succeeding.", "action": "Capture a run.", "expectedResult": "PNGs under ArtStaging/captures/<run>/ and manifest.json listing source, tool, timestamp and window for each.", "verificationMethod": "Unit test on files and manifest."},
 {"startingCondition": "GPU machine; fresh UE 5.8 and Unity 6.3 projects with the imported character.", "action": "Artis captures the editor views via the skill.", "expectedResult": "Images show only the editor or game view window.", "verificationMethod": "Attached PNGs, independently reviewed."}
]}
```

---

## (d) Sprint changes

- **Sprint 1:**
  - **Goal:** replace with "Every agent started in a Unity, Unreal or Godot folder is told the engine and its official agent surface and reads the pinned gamedev skills router; the folder page shows detection and the override."
  - **Tickets:** 7, unchanged.
  - **Entry:** [], unchanged.
  - **Human checkpoint:** append "In a Godot fixture the chat names the godot CLI surface." [EB pick 5–6], [CR EB5]
- **Sprint 2:**
  - **Goal:** replace with "In a Unity or Unreal folder on the GPU machine, the skitarii-artis agent builds, rigs, animates, self-checks, validates and imports a model through Blender MCP and the official editor connection (Unreal MCP over HTTP with Epic's skill; Unity CLI), with window-scoped captures as evidence and the toolchain installed or detected from the app."
  - **Tickets:** 10 → 12 (NEW-1, NEW-2).
  - **Entry:** append n3: "The person has Unity Hub with Unity CLI ≥1.1.0 and a Unity account for `unity auth login`."
  - **Human checkpoint:** append "Check the asset-gate report, that captures show only the editor window, and that no `.mcp.json` appeared in the project." [EB §2.4], [CR EB2a, MUST 6–7]
  - **Agent rollout evidence:** append "Inventory `gamedev-vendor-skills/unreal` in the packaged app."
- **Sprint 3:** unchanged (8 tickets).
- **No new sprint.** Game QA becomes a sibling epic (Magos decision; [CR §4a]).

---

## (e) Rationale additions

### Selected approach (append)
- **Vendor skills with the connection they teach.** Epic's `unreal-mcp` skill (MIT) ships in Sprint 2 alongside DM-649, so it never teaches a tool the agent cannot reach. Only the skill folder is vendored, and a DM override note supersedes any setup step that writes into the repository [EB §3.3], [CR EB3a].
- **One `mcpServer` union (stdio | http).** Unreal MCP is HTTP-only and runs inside the editor [FC2 #3]. Remote generators in the sibling epic need the same field [CT §1b], [CR MUST 2].
- **Default-deny app-owned proxy for paid caps.** No MCP server honours a budget field, and a tool-level allowlist closes the bypasses (unknown tools, generator keys inside mcp-for-blender) [A3 §1.1–1.2], [CR MUST 3, §5.3].
- **Detect before install, and detect only where vendors install.** The Unity CLI comes with Unity Hub. Blender: detect an existing install first [EB §2.6], [BQ §2.3], [CR EB2].
- **Window-scoped, engine-native capture only**, because evidence is published [BQ §2.4], [CR MUST 7].

### Risks (append)
- **Telemetry on by default** in mcp-for-blender (its README says the data may be used to train AI models), Tripo CLI, Unity CLI and Unreal MCP (`EnableAnalytics`). DM sets opt-outs and discloses them [A3 §1.2, §3.1], [EB §3.1, §3.4], [FC2 #9], [CR MUST 8].
- **Unauthenticated loopback control planes that execute code:** Unreal MCP (`execute_tool_script`), the Blender socket on 9876, the Unity Pipeline local HTTP. Start them on demand and stop them with the managed process [EB §3.1], [A3 §1.2], [CR §5.5].
- **Writes by vendor setup commands:** Unreal `GenerateClientConfig` writes `.mcp.json` and a Codex TOML; Unity `pipeline install` writes client skill folders. DM never runs the former. The latter goes to D7, and the TC-W test guards both [EB §2.3–2.4], [CR MUST 6].
- **Desktop leak in evidence:** the Unity capture fallback is whole-desktop. NEW-2 rejects it [BQ §2.4].
- **Experimental and preview churn.** Unreal MCP is Experimental in 5.8. UE 5.9 (Preview 2) auto-starts the server but still needs `AllToolsets` (UE-412135). Keep the 5.8 pin [EB §2.8], [BQ §2.7], [CR §3.14].
- **Fresh pins:** mcp-for-blender 2.3.4 was published on the research day, and Unity CLI 1.1.0 three days earlier. DM-645 pins what it ran [CR §5.10].
- **Generated-asset licences.** Hunyuan3D 2.1 excludes the EU, UK and South Korea, and the exclusion reaches output. The provenance licence policy refuses it [FC2 #15].
- **Credits in acceptance.** A character base effectively means Tripo, because Poly Haven has no rig-ready characters (an inference). Sprint 2 acceptance therefore spends credits unless the person supplies a CC0 base (D3) [A3 §2.1], [CR SHOULD 6].

### Evidence-inspected and Risks text fixes (replace)
- "UniRig (MIT) needs a CUDA GPU over 8 GB" → "UniRig (MIT) needs a CUDA GPU with at least 8 GB; its successor SkinTokens needs at least 14 GB" [FC1 #10], [FC2 #11].
- "Unity deprecated its in-Editor MCP in favour of the Unity CLI + Pipeline package" → "Unity deprecated the in-Editor MCP of `com.unity.ai.assistant`; the Unity CLI (GA 1.1.0, 2026-11-25) replaces it and keeps an MCP mode (`unity mcp`)" [FC1 #8], [FC2 #4].
- "Unity CLI is new" → "Unity CLI is GA (1.x compatible)" [BQ §2.1].
- "`tripo-mcp` (MIT, official, API key, credits)" → "`tripo-cli` (npm, MIT, official CLI with `tripo mcp`, API key, credits)" [A3 §2.1], [FC2 #8].
- "AssetRipper is GPL-3.0 with a headless mode" → "AssetRipper is GPL-3.0; its headless mode is a local web/MCP server, not a CLI" [FC1 #12].
- "Unreal 5.8 ships an experimental Unreal MCP plugin" → "Unreal 5.8 ships the experimental Unreal MCP plugin (`ModelContextProtocol`, needs `AllToolsets`, HTTP only)" [FC1 #7], [FC2 #1–#3].

### Non-goals (amend)
- **Replace** "Third-party Unity MCP plugins (openclaw), Sketchfab, Hyper3D, Rokoko." **with** "Third-party Unity MCP plugins (e.g. `CoplayDev/unity-mcp`, `IvanMurzak/Unity-MCP`), Sketchfab, Hyper3D, Meshy, Hunyuan3D, Rokoko, and mcp-for-blender's built-in third-party generators." Sources: [EB §2.7], [A3 §1.2], [CR EB8].
- **Replace** the first non-goal **with** "Writing skills, agents or MCP config into the person's repository or into user-global agent-client config. Capability setup writes only to the app-owned capability folder, per-chat files, the confirmed editor-connection project edits and the `reference_corpus/` gitignore line." [CR MUST 6]
- **Append:**
  - "Audio, 2D, narrative, localization and lip-sync tooling (sibling 'Game content toolchain' epic)."
  - "Build/test/playtest automation, packaged-build capture and visual diff (sibling 'Game QA' epic)."
  - "Capabilities for engines other than Unreal and Unity."

### Rejected alternatives (append, with reasons)
- `tripo-mcp`: alpha, idle since 2025-04, needs the GUI-installed Tripo Blender add-on [FC1 #6], [A3 §2.1].
- Windows-MCP: all tools on by default (PowerShell, FileSystem, Registry), and an unanswered consent countdown hands over the desktop. Telemetry goes to PostHog. Screenshots are desktop-wide [CR BQ4], [FC3].
- Sentry as a playtest capability: cloud upload of crash data. `sentry-mcp` is FSL-1.1 [CR BQ8].
- AltTester: GPL SDK inside the game, paid CLI [CR BQ13].
- DeepMotion: uploads the person's video [CR AN8].
- Licence rejections:
  - Hunyuan3D 2.1 / Part: territory clause reaching output [FC2 #15].
  - Stable Fast 3D / SPAR3D: revenue cap [A3 §3.1].
  - HY-Motion: territory clause, 24–26 GB VRAM.
  - GVHMR: non-commercial code.
  - FlowHMR: non-commercial weights.
  - WHAM, 4D-Humans, MDM, MoMask: SMPL or HumanML3D non-commercial.
  - AMASS: non-commercial.
  - LAFAN1: CC BY-NC-ND [AN §1.5].
  - MusicGen/AudioGen, F5-TTS, XTTS-v2: non-commercial weights [CT §1a].
  - TexturePacker: free tier non-commercial [CT §1a].
- Phaser Game Agent MCP: paid cloud [EB §3.17].
- Community live MCPs `godot-ai` (telemetry, global config writes) and `bevy_brp_mcp` (cargo install, game code change) [CR EB7].
- Unity's own skills (Companion License, not OSI) are not vendored [CR EB3b].
- Video-to-motion spike: no viable candidate on 12–16 GB that is not cloud [CR §4b].

---

## (f) Decisions for the person

Critic IDs are in brackets.

| # | Confirmed decision touched | Options | Recommendation | Evidence |
|---|---|---|---|---|
| D1 [CR D1] | "One epic, three sprints" | (a) Game QA as a sibling epic; (b) Sprint 4 here; (c) a new sprint before Artis | **(a)** (the Magos chose this structure). Only NEW-2 and the DM-657 build commands stay here. | [BQ §1 NEW-S], [CR §4a] |
| D2 [CR D4] | "Pack source: vendored pinned release" (extended to vendor skills) | (a) Epic MIT `unreal-mcp` only, in Sprint 2; (b) also Unity's skills under the Companion License; (c) neither | **(a)** | [EB §3.3, §3.6] |
| D3 [CR D2] | "Asset sources: Poly Haven and Tripo" | (a) add ambientCG (CC0, API); (b) also person-supplied Kenney/Quaternius downloads; (c) unchanged | **(a)+(b)**: zero cost, no key, cuts Tripo spend in acceptance. Record each Quaternius kit's licence. | [A3 §3.5], [CT §1b], [CR AS8] |
| D4 [CR D3] | "UniRig optional through WSL2" | (a) UniRig; (b) SkinTokens (≥14 GB); (c) Tripo hosted rigging (credits, mesh upload, non-Rigify); (d) drop DM-652 | **Probe first.** If WSL2 and VRAM pass: (b), else (a). Use (c) as the fallback when local fails. *The critic prefers (c) as the default; see Disagreements.* Rigify stays required. | [A3 §1.4, §1.6], [FC2 #11] |
| D5 [CR D5] | "Engine connections: official only (Unreal MCP + Unity CLI)" | (a) extend to other engines' own surfaces as capabilities in a follow-up epic; (b) text hints only (Sprint 1); (c) unchanged | **(b) now, (a) later.** | [EB pick 5], [CR EB5] |
| D6 [CR D8] | Kimodo (generation, not training on the corpus) | (a) DM-645 Q12 probe only; (b) optional ticket gated on the probe; (c) none | **(a)**, then (b) in a later revision if GO. Requires the person to accept Meta's Llama 3 licence and provide an HF token. | [AN §1.2], [FC2 #13], [CR AN2] |
| D7 [CR D6] | "Nothing written to deliver skills" | If `unity pipeline install` cannot skip its client-skill install: (a) accept with disclosure, and `unity skill uninstall` on Revert; (b) isolated HOME/profile (may break auth, an inference); (c) skip the Pipeline (loses `unity command`) | **(a)**, only after DM-645 Q7 lists the exact folders written. | [EB §2.4], [CR EB2c] |
| D8 [CR D7] | Artis scope (body animation) | (a) lip-sync/facial (Rhubarb, MetaHuman audio) in the sibling content epic's voice sprint; (b) a ticket here | **(a)**: Tripo and Rigify bases have no viseme shape keys. | [AN §1.3], [CR AN3] |
| D9 [CR D9] | Capability consent model | Telemetry opt-out by default for every tool vs vendor defaults | **Opt-out by default**, with disclosure. | [CR MUST 8] |
| D10 [CR D10] | "Artis is MCP first with mcp-for-blender" | Switch to the Blender Lab MCP if the DM-645 comparison favours it | **Keep mcp-for-blender.** Ship one Blender MCP. | [A3 §1.5], [FC2 #10], [CR AS5] |

No confirmed decision is reversed by this proposal except through a row above.

---

## (g) Sibling epic outlines

### G1. "Game content toolchain: audio, 2D, narrative and localization" (outline only)
- **Outcome:** in a detected game folder, agents produce and check non-3D content with pinned, licence-vetted tools. Every generated file is recorded in provenance with its service or weight licence, following this epic's DM-650 licence policy.
- **Dependencies:**
  - the Capabilities epic, plus a **detect-only** installer kind (cross-epic ask);
  - this epic's Sprint 1 (detection), DM-646 (`mcpServer` union) and DM-648 (paid-generation proxy).

  It must reuse these, not invent new ones [CR §4c]. Before sizing, check whether pack v2.0.0 already has audio, 2D and narrative skills [CT §4].
- **Sprint A (deliverable; any machine):** deterministic CLIs and skills [CT §1c N1, N2, N5], [CR CT1–CT4, CT9, CT13]. Capabilities:

  | Tool | Licence / source | Notes |
  |---|---|---|
  | `inkjs` (`inkjs-compiler`) | MIT, 2.4.0 [FC2 #19] | |
  | `jsfxr` | Unlicense | |
  | Yarn Spinner `ysc` | MIT | Pin from the YarnSpinner-Console repo; 3.3.0 was read from core [FC2 #18] |
  | Tiled | GPL app; maps are the person's | |
  | LDtk JSON schema | 1.5.3 | |
  | gettext + translate-toolkit | | |
  | Aseprite | Detect-only | EULA forbids redistribution [FC2 #20] |

  Skills: `sprite-pipeline`, `level-data`, `narrative-compile`, `sfx-procedural`, `localization`.
- **Sprint B (person's API keys):** ElevenLabs SFX/TTS (official MIT MCP; the free plan is non-commercial and needs attribution, so a plan acknowledgement is required; `ELEVENLABS_MCP_BASE_PATH` points to staging). Plus **one** of PixelLab or Retro Diffusion (remote HTTP MCP), behind the HTTP-flavoured DM-648 proxy [CR CT7–CT8].
- **Sprint C (GPU machine):**
  - ACE-Step 1.5, **base model only** (MIT; under 4 GB; XL needs ≥12 GB [FC2 #17]);
  - Kokoro-82M placeholder voice (Apache-2.0; espeak-ng is GPL-3.0+, kept as a separate process and never put into game content);
  - one shared ComfyUI for 2D, audio and 3D (GPL; comfy-mcp is AGPL or commercial) with a per-model allowlist [CR CT5, CT6, CT11, AS7];
  - lip-sync per D8 (Rhubarb v1.14.0, MIT [FC2 #14]).
- **WATCH there:** Stable Audio Open (revenue attestation), Material Maker, FMOD/Wwise, Crowdin, UE PCG (already reachable through Unreal MCP) [CR CT12–CT16].

### G2. "Game QA: build, test and capture" (outline only; Magos decision)
- **Outcome:** in a detected Unity, Unreal or Godot folder, any agent can build the game, run its tests, launch the packaged build, and attach a normalized pass/fail summary plus window-scoped screenshots and a short clip.
- **Entry:** this epic's Sprint 1 approved; Capabilities complete; GPU machine. It reuses NEW-2's window-scoped capture rule.
- **Sprint A tickets:**
  1. Investigation: Unity `unity build` / `unity test` (NUnit XML); UE `BuildCookRun`, Gauntlet `UE.BootTest`, Automation `-ReportExportPath`; Godot `--export-release`, gdUnit4 (`godot-gdunit-labs/gdUnit4`) and GUT JUnit XML; Bevy `CI_TESTING_CONFIG` [BQ §3.2, §3.5–3.7], [FC3].
  2. `game-qa` skill with parsers into `qa-evidence/<run>/summary.json`.
  3. Run-and-capture harness: engine-native capture first; any OS capture limited to a single window.
- **Later:** pixelmatch baselines; perf artifacts (Unreal Insights `-trace`, Unity profiler log).
- **Rejected there too:** Windows-MCP, Sentry (cloud).
- **WATCH:** RenderDoc [CR BQ4–BQ10].

---

## (h) Deferred / watch list

| Item | Why deferred | Revisit when | Source |
|---|---|---|---|
| Kimodo implementation ticket (`artis-motion-gen`, SOMA allowlist, quarantine of corpus-constrained output) | Probe only (D6); Docker/C++ build; gated Llama; low-VRAM claim unverified | DM-645 Q12 is GO and the person accepts the Llama gate | [AN §1.2], [FC2 #13], [CR AN2] |
| Other-engine capabilities (Roblox Studio MCP, GameMaker `gm-cli` MCP, PlayCanvas editor MCP) | D5 (b) | A non-Unity/Unreal project appears | [EB §3.8, §3.14, §3.15], [CR EB5] |
| Community live MCPs `godot-ai`, `bevy_brp_mcp` | Telemetry, global config writes, game code change | Official equivalents absent and the person asks | [EB §3.10, §3.12], [CR EB7] |
| Video-to-motion: GEM-X (A100 80 GB listed), MetaHuman Markerless (Experimental) | VRAM, terms | Consumer-GPU numbers published | [AN §1.4], [CR AN6–AN7] |
| MotionBricks, ARDY, Audio2Face-3D (UE ≤5.6), Cascadeur, Move API, FreeMoCap | Not scriptable, wrong UE version, or rig needs | Engine plugins catch up | [AN §1], [CR AN9–14] |
| Local 3D generation (ComfyUI TRELLIS.2 / Pixal3D) | ≥24 GB reference; licences unchecked | Sibling C allowlist covers it | [A3 §1.7], [CR AS7] |
| Meshy API, StableGen, Instant Meshes | Paid plan / GPL GUI / dormant | A second provider is needed | [A3 §3.1–3.4], [CR AS9–AS13] |
| Unity official skills / `unity-agent-plugin` | Companion License | Relicensed or the person accepts it | [EB §3.6], [CR EB3b] |
| Blender Lab official MCP as a shipped server | One Blender MCP; git install; name/port clash | mcp-for-blender fails DM-645 | [A3 §1.5], [CR AS5] |
| UE 5.9 (Unreal MCP auto-start, more toolsets) | Preview only | 5.9 GA: drop the plugin-enable step but keep `AllToolsets` | [EB §2.8], [BQ §2.7] |
| Babylon MCP servers, O3DE MCP, Coding-Solo/godot-mcp, Phaser agent | Narrow, idle or paid | — | [EB §3.11, §3.16–3.18] |
| Unity Build Server licence for agents/containers | Build boxes only | DM runs Unity headless off the person's machine | [BQ §2.8] |

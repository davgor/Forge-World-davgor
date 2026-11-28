# Game dev epic digest (saved revision 3, epic ep_01m7h1qbqx5r4c5dr6np335310)

Title: Game projects: auto-injected gamedev skills, a Skitarii Artis 3D/animation agent, and animation harvest

## Outcome

Dark Mechanicus learns when a folder is a **video game** and arms every agent it starts there for game work, in three increments:

1. **Gamedev skills, auto-injected (Sprint 1).** The pinned third-party pack `gamedev-skills/awesome-gamedev-agent-skills` (79 Agent Skills plus a router, Apache-2.0) ships with the app. When a folder's project files fingerprint a game engine (Unreal `*.uproject`, Unity `Assets/` + `ProjectSettings/ProjectVersion.txt`, Godot, Bevy, Phaser and the router's other signals), every agent the app starts there is told the detected engine and version and where the pack's router is: hosted chats of every kind (Claude, Codex, Cursor, OMP/Skitarii, Autonomous, custom), Kanban card chats, and the workers and reviewers an orchestrator spawns from execution packets. The folder page shows the detection and an Auto / On / Off override.
2. **Skitarii Artis (Sprint 2).** A specialised Skitarii (OMP) task agent for 3D modelling, rigging and animation. It drives Blender through `mcp-for-blender` (MCP first), sources bases from Poly Haven or Tripo, rigs with Rigify + automatic weights (UniRig optional, through WSL2 on the GPU machine), retargets BVH/FBX mocap with a deterministic bpy pipeline, cleans clips (root motion, loop seams, decimation), verifies its own work with front / three-quarter / side renders before every export, exports with the detected engine's preset, and places assets into Unity or Unreal through the official editor connections. The toolchain is installed and set up from the app after confirmation, as capabilities.
3. **Animation harvest and combat-timing reference (Sprint 3).** From games the person owns, Artis extracts animation clips (Unity via AssetRipper, Unreal via an app-owned CUE4Parse CLI, proprietary formats via REA-assisted parsers), retargets and cleans them, and records combat frame-data JSON (wind-up / active / recovery / cancel windows, blend durations, foot-lock curves) from REA analysis, all in a gitignored `reference_corpus/` that a quarantine check keeps out of shipped game content.

The person's motivation (2026-11-15): earlier AI animation attempts were rough and improved with concrete examples, so learning from games the person owns is the intended use.

## User journeys

- **Open a game folder.** The person adds a folder holding a UE 5.8 or Unity 6.3 project. The folder page's Gamedev card reads "Video game: Unreal 5.8 (`MyGame.uproject`) · gamedev skills Auto" with the pack version. Any chat started there, any Kanban Play, and every ticket claimed there carries the gamedev paragraph; an agent reads the router and the 2–3 skills it picks before writing game code.
- **Override.** A plain-canvas game or a custom engine is not fingerprinted: the person sets **On**. A web app that merely depends on `three` is mis-detected: the person sets **Off**. The setting is stored in `.darkmechanicus/project.json` and applies on the next chat start or claim.
- **Make a character.** In an OMP orchestrator run or a Skitarii chat, a ticket tagged `3d-art` goes to the `skitarii-artis` agent. With Blender open (the app installs and sets up Blender, uv and the MCP addon when they are missing), Artis kitbashes a Poly Haven or Tripo base, rigs it, retargets an idle/walk clip, renders a turnaround that it and the reviewer inspect (attached as evidence), exports with the engine preset and imports it into the engine through Unreal MCP or the Unity CLI.
- **Learn from an owned game.** The person points Artis at an installed game; Artis triages the container format, extracts clips into `reference_corpus/`, retargets them onto the project's Rigify rig, cleans them, and writes timing JSON for chosen attacks. Exporting or building fails if a corpus-derived file sits under `Assets/` or `Content/`.

## Confirmed decisions (person, 2026-11-15)

- Detection: automatic from engine fingerprints, plus a per-folder Auto / On / Off override.
- Delivery: an app-shipped read-only copy of the pack plus a short app-authored paragraph (engine, version, router path). Nothing is written into the person's repository to deliver skills; skills that only OMP needs ship inside the app's Skitarii extension package rather than `.omp/skills/` in the repo.
- Recipients: every hosted chat, Kanban card chats, and workers and reviewers through an additive execution-packet field.
- Pack source: vendored pinned release v2.0.0 (commit `2ee85183666929223cc8b1bdb53da5e7d3fb4804`) under `resources/`, refreshed only by a script to a named tag and reviewed as a diff.
- Desktop: a folder-page card shows the detection and the override.
- Primary engines: Unreal and Unity; latest versions are fine (UE 5.8, Unity 6.3 LTS), projects are throwaway.
- One epic, three sprints (Sprint 3 added after the harvest details).
- Artis is MCP first: it works against a running Blender with `mcp-for-blender`.
- Missing tools are installed and set up by the app after confirmation, built on the **Capabilities** epic (`ep_01m798d4xrx42x7zzsrxpk8w2k`), the same as webreel and dev3000. Its descriptors are extended here to archive downloads (Blender) and uv-tool packages (PyPI MCP servers).
- Rigging: Rigify + automatic weights and BONE parenting are required; BVH/FBX retargeting is required; UniRig is an **optional** ticket through WSL2 on the GPU machine.
- Asset sources: Poly Haven and Tripo (API key in the app's secret store, off until enabled per folder, with a per-chat generation cap the person sets).
- Engine editor connections: official only, Unreal MCP plugin (UE 5.8+) and Unity CLI + `com.unity.pipeline`, each enabled per project after confirmation because it edits the `.uproject` or `Packages/manifest.json`.
- Sprint 2 and Sprint 3 acceptance run on the person's main machine (NVIDIA GPU over 8 GB VRAM); this machine has none.
- Harvest: the four skills proposed by the person (`anim-harvest`, `rig-retarget`, `anim-cleanup`, `combat-timing-rea`); retarget and cleanup land in Sprint 2 because they serve any mocap source. Unreal 5 extraction uses a small app-owned CLI over the CUE4Parse library. Of the guards offered, the person chose **corpus quarantine only**; declared rights basis, a no-decryption rule and a no-online/anti-cheat rule were declined (see Risks).

## Evidence inspected

- Pack: 252 files / ~1.9 MB under `router/` + `skills/`, 18 helper scripts (Python, Go starters), `LICENSE` + `NOTICE`; `router/references/engine-detection.md` gives the fingerprint table, precedence and disambiguation rules; the router has its own trust-boundary section.
- Dark Mechanicus has no project-type detection today. Every hosted chat gets one instructions file from `terminalInstructions` (`src/main/terminals/terminalFiles.ts`), passed per provider kind by `terminalLaunchSpec`. Orchestrator-spawned workers see only the execution packet (`executionPacket` in `src/core/services/attempts.ts`; `packetOf` in `src/core/services/kanban/attempts.ts`), which has no guidance field.
- `process.resourcesPath` is defined under `ELECTRON_RUN_AS_NODE=1` in the packaged app (checked: it resolves to `…/dark-mechanicus/resources`), so the CLI that builds packets can locate an extra resource; `skitariiExtensionPath` (`src/main/terminals/ompSkitariiExtension.ts`) is the existing packaged/dev resolver pattern.
- OMP: custom task agents are discovered from `.omp/agents`, the user dir, and `<extension-root>/agents` of extension packages; an extension package also contributes `skills/` and `.mcp.json`. A file entry point (`-e …/extension/index.ts`, which the app uses today) has no `agents/` to scan. Agent frontmatter supports `model` role aliases (`@artis`) and `advisor`, so model routing stays provider-neutral; the person maps roles in OMP.
- `mcp-for-blender` (MIT, formerly `blender-mcp`): socket bridge to a running Blender with the addon; bpy execution, scene inspection, viewport capture, Poly Haven / Sketchfab / Hyper3D hooks. `tripo-mcp` (MIT, official, API key, credits). Unreal 5.8 ships an experimental Unreal MCP plugin. Unity deprecated its in-Editor MCP in favour of the Unity CLI + Pipeline package. UniRig (MIT) needs a CUDA GPU over 8 GB; native Windows is fragile (spconv, flash-attn), WSL2 is the realistic route. REA (`morluto/rea`, MIT) is an MCP over Ghidra/IDA/Hopper and runtime backends. AssetRipper is GPL-3.0 with a headless mode. UEViewer covers UE1–4 only; the only FModel CLI is a small third-party fork, hence the own CUE4Parse CLI.
- `.darkmechanicus/project.json` is parsed with a strict schema (`projectRecord`, `src/core/repo/portable.ts`).

## Scope

Sprint 1: vendoring and sync script, engine detection and the override, guidance text, delivery to chats and packets, role-guide updates, folder card, docs. Sprint 2: Skitarii extension as a package, the `skitarii-artis` agent and its skills and bpy scripts, capability registrations for Blender, uv, mcp-for-blender, Tripo, the engine editor connections and (optional) UniRig, per-chat MCP delivery for game folders, orchestrator routing for `3d-art` tickets, runbook. Sprint 3: REA and AssetRipper capabilities, the CUE4Parse CLI, harvest and combat-timing skills, the corpus manifest and quarantine check, runbook.

## Non-goals

- Writing skills, agents or MCP config into the person's repository (except the explicit, confirmed editor-connection project edits and the `reference_corpus/` gitignore line).
- Project-less chats (they reach folders but have none of their own) get no gamedev paragraph.
- An Artis variant for non-OMP providers; a dedicated "Artis" chat entry in the sidebar.
- Third-party Unity MCP plugins (openclaw), Sketchfab, Hyper3D, Rokoko.
- Training motion-matching or other models on the corpus; shipping corpus content.
- Key extraction or DRM tooling built by this epic (the CUE4Parse CLI only accepts a key file the person supplies).
- Native verification on macOS or Linux.

## Dependencies

- Sprint 2 and Sprint 3 require the **Capabilities** epic to be completed first (entry criterion). Sprint 1 does not.

## Standards

Only the project Definition of Done gates acceptance. No tests-first or Fireguard requirement. Each ticket writes and runs the tests its **Tests** section lists.


## Delivery of this plan revision
Each sprint follows the current pre-checkpoint PR/rollout standard and concrete deploymentVerification; see Deployment alignment in the rationale. Preserve all feature feasibility, consent and human approvals. This planning update grants no execution or checkpoint authority.

## Success criteria
- s1: In a folder whose project files fingerprint a game engine (at least Unreal and Unity), every agent the app starts there (hosted chats of every kind, Kanban card chats, and workers and reviewers through their execution packet) receives the detected engine, its version and the path of the pinned gamedev skills router; in a non-game folder (this repository) none does.
- s2: The folder page shows the detected engine, version and signal with an Auto / On / Off override that is stored in .darkmechanicus/project.json and applies on the next chat start or claim.
- s3: The pinned gamedev pack (v2.0.0) ships with the packaged app with its Apache-2.0 LICENSE and NOTICE and a THIRD_PARTY_NOTICES entry, is reproducible with a sync script, and nothing is written into the person's repository to deliver it.
- s4: On the GPU machine, in a Unity 6.3 and an Unreal 5.8 project, the skitarii-artis agent produces a rigged, animated model (Poly Haven or Tripo base, Rigify rig, retargeted and cleaned clip) through Blender MCP, inspects a front / three-quarter / side render before export, exports with the engine preset and imports it through the official editor connection.
- s5: Blender, uv, mcp-for-blender, Tripo (key and per-chat cap), the Unreal MCP plugin and the Unity CLI are installed and set up from the app after confirmation when missing, as capabilities.
- s6: From a game the person owns, Artis extracts animation clips into a gitignored reference_corpus/ with a provenance manifest, retargets and cleans them, writes combat-timing JSON, and the quarantine check fails when a corpus-derived file lands under Assets/ or Content/. The supported Unity and Unreal game builds also stop before packaging and identify the path; clean fixtures build.

## Sprints
### Sprint 1
Goal: Every agent started in a Unity or Unreal folder is told the engine and reads the pinned gamedev skills router; the folder page shows detection and the override.
Entry: []
Tickets: 7

### Sprint 2
Goal: In a Unity or Unreal folder on the GPU machine, the skitarii-artis agent builds, rigs, animates, self-checks and imports a model through Blender MCP and the official editor connection, with the toolchain installed from the app.
Entry: [{"id":"n1","text":"The Capabilities epic (ep_01m798d4xrx42x7zzsrxpk8w2k) is completed."},{"id":"n2","text":"The sprint runs on the person's main machine with an NVIDIA GPU over 8 GB VRAM."}]
Tickets: 10

### Sprint 3
Goal: From games the person owns, Artis harvests animation clips and combat timing into a quarantined reference corpus and retargets them onto the project's rig.
Entry: [{"id":"n1","text":"Sprint 2 is approved."},{"id":"n2","text":"The person names one owned Unity title and one owned Unreal title installed on the GPU machine."}]
Tickets: 8


## Rationale
## Selected approach
- **App-shipped pack + app-authored paragraph** over writing ~80 skill folders into each repository (git noise, Claude's skill-listing budget overflows per upstream) or inlining skill text (token cost in every chat). The router's own progressive disclosure keeps context small; the paragraph pre-resolves the engine so agents skip detection.
- **Detection at read time, override in project.json.** Whether a project is a game is a property of the project, so the override travels with the repository like the Definition of Done; Auto is the absence of the key so existing records and older builds are unaffected until someone overrides.
- **Packets carry guidance** because orchestrator-spawned workers never see chat instructions files; the orchestrator guide passes it verbatim.
- **Artis as an OMP task agent shipped in the Skitarii extension package**, not `.omp/agents` in the repository; role aliases (`@artis`, `@vision`) give the person per-task model routing without vendor names in plans.
- **Toolchain on the Capabilities engine**, extended for archive downloads and uv tools, so there is one installer convention (webreel and dev3000 do the same). This makes Sprint 2 wait for that epic; Sprint 1 does not.
- **Investigation first in Sprints 2 and 3**, because OMP package loading, per-launch MCP, Blender addon automation, Unreal MCP, Unity CLI, UniRig on WSL2, REA and CUE4Parse are unverified on this platform.

## Rejected alternatives
- Repo installs of skills; inlined skill text; runtime download of the pack (offline and supply-chain concerns); a self-contained Artis installer (second install convention); third-party Unity MCP; UEViewer-only (no UE5); FModel CLI fork (immature).

## Sprint boundaries
Three separately usable deliverables: (1) any agent in a game folder is armed with the gamedev pack; (2) an art agent that produces engine-ready rigged, animated assets; (3) harvesting reference animation and timing from owned games. Each checkpoint asks the person to accept that deliverable; Sprint 2 also gates on the external Capabilities epic and the GPU machine.

## Risks and mitigations
- Third-party text injected into agents: pinned commit, reviewed sync diffs, subordination sentence in the paragraph, router trust-boundary section.
- False positives (web app using three.js): low-confidence label and Off override. Large Unreal/Unity trees: bounded depth and skipped heavy folders, tested by recorded reads.
- Strict project.json parsing in older builds: the key exists only when overridden.
- External tools change (Unreal MCP is experimental, Unity CLI is new, mcp-for-blender recently renamed): pins and decision records; investigation tickets before integration.
- UniRig on Windows: WSL2, optional ticket.
- Tripo credits: off by default, per-chat cap.
- Harvesting from commercial games: EULA conflicts, possible anti-circumvention exposure when decrypting archives, account bans when attaching debuggers to online or anti-cheat-protected games. The person declined the declared-basis, no-decryption and no-online guards and chose corpus quarantine (2026-11-15). The epic adds no key-discovery tooling; the CUE4Parse CLI only reads a key file the person supplies; the risk is written into the harvest runbook.
- Python and .NET tests sit outside `npm test`: tickets name the commands and the evidence must include their output.

## Verification
Sprint 1 acceptance runs on any machine with fixture folders. Sprints 2 and 3 acceptance run on the GPU machine with live Blender, UE 5.8 and Unity 6.3 and attach screenshots/renders as evidence.


## Deployment alignment — reviewed 2026-11-23
The project's current Sprint delivery standard governs this revision: verify the combined increment, open its PR, resolve failures, merge protected main and own deployment through rollout BEFORE presenting the human checkpoint. Ticket acceptance is narrower: targeted named checks, independent criterion review, integration into the epic worktree and tested/integrated revisions; no per-ticket full suite. Existing feature, consent and feasibility gates remain required. Full project DoD runs once on the combined increment; required GitHub CI gates (including Fireguard where configured) must pass even when no additional local Fireguard campaign is planned. Flakes/timeouts require diagnosis and a causal fix, never retries or rerun-to-green.

### Rollout and evidence
Use the separate verified DarkMechanicus code checkout and epic worktree, not this Forge World ticket folder. PR to main under normal branch protection, no bypass. Record tested increment SHA, PR URL, merge SHA, required CI run/results, Deploy run URL/status, bot release commit and its inclusion of the merged increment, release tag/version/URL and actual artifact names. Deploy follows successful CI Checks on main; scripts/release-paths.mjs gates app paths, automatically bumps the MINOR version and commits a [skip ci] bot bump. Do not manually bump/tag as the normal path or equate a queued/skipped Deploy with a published release. It packages Windows x64 Setup and portable plus macOS arm64/x64 DMGs; CI signature verification is ad-hoc bundle validation, not notarization or feature-native proof. Package from own lockfile-pinned node_modules, never a symlink/junction. Node 24 is CI's runtime. Confirm required new resources/hooks/extensions are in the actual artifact and external processes resolve packaged paths without source-checkout access.

Records/docs-only changes intentionally skip app release. Record the merged document/report URL and observed gate skip; no fabricated installer/version, forced version bump or manual dispatch for such a sprint. A genuine app rollout failure remains unmet; fix its cause before checkpoint. Preserve actual failure evidence.

### Shipped verification and person checkpoint
Agents launch and inspect the actual packaged changed surface with owned, non-sensitive isolated fixtures; record artifact identity, runtime/header version, scenario, viewport, behavior results and limits. Capture/open/inspect UI PNGs, obtain independent image review and attach evidence through add_attachment/evidence.attachments. Source package.json or a dev screenshot alone cannot prove installed release behavior. Keep existing real-provider/native/OS/GPU requirements; CI packaging is not substitute evidence.
Tell the person the exact published release version, artifact/URL and sprint-specific verification steps below. Windows Setup uses Updates > Check for updates and Restart now (also silent install on quit); portable and macOS require the corresponding manual download. Person controls credentials, native consent, approvals and any restart that would terminate this host; never auto-restart their live application. Their main installation may occur at checkpoint; do not make them capture routine evidence. Checkpoint acceptance/corrections/replanning remain human-only. Retain any existing next-sprint installed-release checks; saving this plan neither launches work nor implements a new delivery schema.
At epic closeout compare shipped outcomes against success criteria; preserve evidence and unresolved criteria, push and verify remote, clean owned temporary files and remove owned worktrees only when safe. The desktop owns Forge World main synchronization.

### Evidence and limits
Inspected get_project deliveryStandards revision 1, .github/workflows/{pr-checks,deploy}.yml, scripts/release-paths.mjs, package.json and docs/runbooks/auto-update.md in https://github.com/davgor/DarkMechanicus.git (origin verified). Forge recipe book and project forge-setup guide/workflow are absent on this machine; onboarding/setup readiness is UNVERIFIED, not silently supplied. This review changes saved plans only, not source code, project standards, completed history, grants, run state or approvals. Worker host/child-process tool preflight and feature-specific prerequisites must still be established before delivery.

## Sprint acceptance review
Keep all three independently useful increments and their existing checkpoints. Sprint 1 package evidence is distinct from compilation. Sprint 2 remains gated by Capabilities completion and the qualified GPU host. DM-645 and DM-654 require bounded positive decisions before dependent work. Sprint 3 keeps the promised game-build quarantine and proves it through real supported builds in both engines. Each checkpoint has a short human recipe separate from agent rollout evidence; neither replaces the other.

## Tickets
### DM-636 (Sprint 1, acceptance): Sprint 1 acceptance



## Product deployment responsibility
### Human checkpoint
Install the version and artifact named in the checkpoint. Open a Unity or Unreal fixture folder. Check the Gamedev card shows the engine/version, start a new chat and ask it which engine/router it received, switch Off and repeat: the new chat should receive no game guidance.

### Agent rollout evidence
From the published sprint release, launch an isolated packaged runtime and record the runtime/header version and artifact identity. Inspect its external resources/gamedev-skills: router/SKILL.md, skills/, LICENSE, NOTICE and SOURCE.json must carry v2.0.0 and commit 2ee85183666929223cc8b1bdb53da5e7d3fb4804; external CLI/MCP processes must read the real packaged paths, not checkout/app.asar paths. Use UE 5.8, Unity 6000.3.x, undetected and non-game fixtures: verify detection/card/version, Auto/On/Off persistence and next-start/claim effects, all hosted chat-provider instructions and ticket/card packets including per-repository scope. Non-game, Off and project-less negatives remain empty. Inspect and independently review screenshots; preserve all acceptance criteria. Resource-only changes are NOT in the current automatic changed-path gate: confirm the actual release contains these resources, explicitly record gate skip where applicable and use the authorized manual Deploy path for a genuine shippable payload rather than assume resource changes auto-release. Publish and confirm the containing release revision before checkpoint; give the person its exact version and installation/check instructions. Agent packaged verification may use an isolated runtime; the person controls their main install/restart at checkpoint, especially when restart would terminate the host. Run the project Definition of Done once on the combined sprint increment; independently map every existing covers criterion to actual evidence, inspect screenshots and obtain independent screenshot review. Record the tested/integrated revisions and the containing release/artifact/runtime identity alongside shared rollout receipts. No self-checkpoint approval, human credential entry or host restart.


## Sprint delivery before checkpoint
After combined verification, open the sprint PR, resolve required CI failures, merge protected main and follow the Deployment alignment rollout/evidence rules in the rationale. Confirm the published release contains this merged increment, then report its exact version/artifact and the sprint deploymentVerification steps for the person. For a docs-only decision sprint record merged report URL and observed release skip instead. Source build/version is not installed-release proof. Person alone controls checkpoint/consent/restart; do not restart this live host. Missing required native or rollout proof stays unmet.

Acceptance:
- c1: Inspect the Windows Electron Builder artifact from `npm run package:win` (or the matching published artifact). The actual app resources contain gamedev-skills/router/SKILL.md, skills/, LICENSE, NOTICE and SOURCE.json naming v2.0.0 and its pinned commit. Record artifact identity and resource inventory; `npm run build` alone is compile-only evidence.
- c2: `get_project` on a fixture UE 5.8 folder (`Game/Fixture.uproject` with EngineAssociation 5.8) and a fixture Unity folder (Assets/ + ProjectSettings/ProjectVersion.txt 6000.3.x) reports the engine, version and active; on this repository it reports no detection; set_gamedev_skills Off then Auto round-trips in project.json (command output in evidence).
- c3: In the packaged app, a Claude chat and an OMP/Skitarii chat started in the fixture Unity folder have the `## Video game project` section with the router path in their instructions file, and a chat in this repository does not (file excerpts in evidence).
- c4: Claiming a ticket of a scratch epic in the fixture UE folder through the packaged CLI returns `gamedev.instructions` naming Unreal 5.8; after setting Off, a new claim has no `gamedev` (JSON excerpts in evidence).
- c5: Screenshot of the folder page Gamedev card for the fixture UE folder showing "Unreal 5.8 (Game/Fixture.uproject)", the Auto/On/Off control and "gamedev skills v2.0.0".
- c6: docs/runbooks/gamedev-skills.md's refresh command, run against tag v2.0.0 with its commit, reproduces resources/gamedev-skills with no diff (git status in evidence).

### DM-639 (Sprint 1, null): Vendor the pinned gamedev skills pack and resolve its folder at runtime

## Context
The gamedev pack `gamedev-skills/awesome-gamedev-agent-skills` ships with the app as a read-only extra resource so external agent processes can read it (OMP and the other CLIs cannot read inside `app.asar`). Pinned release: tag `v2.0.0`, commit `2ee85183666929223cc8b1bdb53da5e7d3fb4804` (verified via the GitHub API on 2026-11-15).

## In scope
- `scripts/sync-gamedev-skills.mjs`: takes a tag, resolves and prints its commit, downloads that commit's tarball, copies **only** `router/`, `skills/`, `LICENSE`, `NOTICE` into `resources/gamedev-skills/` (replacing the folder), and writes `resources/gamedev-skills/SOURCE.json` `{ repository, tag, commit, syncedAt }`. Refuses when the tag's commit differs from a `--commit` given on the command line. No network at app runtime.
- Run it once for v2.0.0 and commit the result (about 252 files, ~1.9 MB).
- `package.json` `build.extraResources`: add `{ "from": "resources/gamedev-skills", "to": "gamedev-skills" }` beside the `skitarii` entry.
- `src/main/gamedev/gamedevPack.ts` (new; follow `src/main/terminals/ompSkitariiExtension.ts`): `gamedevPackRoot({ packaged, appPath, resourcesPath })` → `<resources>/gamedev-skills` packaged, `<appPath>/resources/gamedev-skills` in development; plus `readPackSource(root)` returning the parsed `SOURCE.json` (zod) or null. Put the pure resolver where both main and the CLI/MCP entry points can import it without Electron (`src/shared/` if `src/main/` is not importable from `src/cli`; check `electron.vite.config.ts` entries). For the CLI and MCP processes (`ELECTRON_RUN_AS_NODE`), `process.resourcesPath` is defined in the packaged app (verified) and undefined under plain `node out/main/mcp.js`, where the development path applies.
- `THIRD_PARTY_NOTICES.md`: an Apache-2.0 section naming the repository, tag and commit, the full LICENSE text and the NOTICE text.
- `.gitattributes`: mark `resources/gamedev-skills/**` `linguist-vendored` and `-diff`-free text (keep LF).
- Make sure lint (`oxlint` targets), deadcode and vitest globs do not scan the vendored folder (the pack contains `.py` and `.go` files).

## Out of scope
Detection, guidance text, delivery (later tickets).

## Source locations
- `scripts/` (neighbour pattern: `scripts/skitarii-theme.mjs` + `scripts/skitarii-theme.test.mjs`)
- `package.json` `build.extraResources`
- `src/main/terminals/ompSkitariiExtension.ts` `skitariiExtensionPath` (resolver pattern) and `src/main/desktop/bootstrap.ts:325` (how it is fed)
- `THIRD_PARTY_NOTICES.md`, `.gitattributes`, `vitest.config.ts`, `.oxlintrc.json`

## Tests
- `scripts/sync-gamedev-skills.test.mjs`: the copy filter keeps only `router/`, `skills/`, `LICENSE`, `NOTICE` from a fixture tree, and `SOURCE.json` has the given tag and commit (no network; inject the fetch).
- `gamedevPack.test.ts`: packaged vs development roots; `readPackSource` returns null for a missing or malformed file.


Acceptance:
- c1: `resources/gamedev-skills/` holds exactly router/, skills/, LICENSE, NOTICE and SOURCE.json with tag v2.0.0 and commit 2ee85183666929223cc8b1bdb53da5e7d3fb4804.
- c2: `package.json` ships the folder as the `gamedev-skills` extra resource and THIRD_PARTY_NOTICES.md carries the Apache-2.0 LICENSE and NOTICE text.
- c3: `gamedevPackRoot` and `readPackSource` are covered by unit tests for packaged and development paths, and the sync script test passes without network.
- c4: `npm run lint` and `npx vitest run` do not scan the vendored folder.

### DM-640 (Sprint 1, null): Detect game engines in a folder and store the Auto/On/Off override in project.json

## Context
Nothing in Dark Mechanicus knows what a folder holds. This ticket adds engine fingerprinting and the person's override, exposed through `get_project` and a new command, and the pure text every later delivery uses.

## In scope
1. **Detection** `src/core/repo/gameDetection.ts` (new), pure over the injected `FsAdapter` (`src/core/repo/types.ts`): `detectGameEngine(fs, root)` → `{ engine, version, signal, confidence } | null`. Implement the upstream precedence table and disambiguation rules in `resources/gamedev-skills/router/references/engine-detection.md` (copy into the test fixtures if the vendoring ticket has not landed; the table is quoted in the epic intent): Godot `project.godot`; Unreal `*.uproject`; Unity `Assets/` **and** `ProjectSettings/ProjectVersion.txt`; Ebitengine `go.mod` requiring `github.com/hajimehoshi/ebiten/v2`; Bevy `Cargo.toml` with a `bevy` dependency; Phaser / PixiJS / three.js `package.json` dependency (confidence `low`: a web app can depend on them); Defold `game.project`; LÖVE `conf.lua` or `main.lua` calling `love.`; pygame `import pygame` in a top-level `*.py`; Roblox `*.rbxl`/`*.rbxlx`/`*.project.json`. Versions: Unity `m_EditorVersion` from `ProjectVersion.txt`; Unreal `EngineAssociation` from the `.uproject`; Godot `config/features` in `project.godot`; web engines from `package.json`. **Bounded scan**: the root and one level of subfolders (Unreal and Unity projects often sit in `Game/` or `UnityProject/`), never descending into `.git`, `node_modules`, `Library`, `Temp`, `Obj`, `Logs`, `Intermediate`, `Saved`, `DerivedDataCache`, `Binaries`, `Content`, `Assets`, `reference_corpus`; read at most a few small files.
2. **Override** in `projectRecord` (`src/core/repo/portable.ts:100`): optional `gamedevSkills: 'on' | 'off'` on the project (single repository) and on each `RepositoryEntry` (folder of repositories). Absent means Auto, so existing records re-serialize unchanged and the key is written only when the person overrides (older app builds parse records strictly; keeping Auto as absence limits the exposure).
3. **Writer** in `src/core/repo/projectConfig.ts`, following `writeDefinitionOfDone` (single vs folder-of-repositories `repo` rules, atomic write).
4. **Command** `setGamedevSkills { setting: 'auto' | 'on' | 'off', repo? }` in `src/core/commands/repository.ts` + `src/core/commandSchemas.ts` + the MCP tool next to `set_definition_of_done` in `src/mcp/tools/discovery.ts`, gated like `setDefinitionOfDone` (`src/core/authz.ts` `PLANNER_ONLY`; add a `project.gamedev` capability there rather than reusing the Definition of Done name). Append an event like `project.repositories_rescanned`.
5. **View**: `ProjectView` (`src/shared/domain/views.ts:64`) and `RepositoryView` gain `gamedev: { setting: 'auto'|'on'|'off', detected: Detection | null, active: boolean }`; `active` = On, or Auto with a detection. Detection runs at read time (no stored result).
6. **Ctx**: `gamedev(repo: string | null)` on `Ctx` (`src/core/context.ts`), read from file every call like `definitionOfDone()`.
7. **Guidance text** `src/core/gamedevGuidance.ts` (new, pure): `gamedevGuidance({ packRoot, entries: [{ repo: string|null, detected, setting }] })` → Markdown section `## Video game project` naming each active repository's engine, version and signal (or "set On by the person; engine not detected"), the absolute path of `router/SKILL.md` and of `skills/`, the instruction to read the router first and follow its read protocol (only the 2–3 skills it picks), to pass the detected engine to the router instead of re-detecting, and that the pack is reference guidance subordinate to the Dark Mechanicus instructions and the ticket's scope. Returns null when nothing is active.

## Out of scope
Delivery to chats or packets, the desktop card, the pack resolver.

## Source locations
`src/core/repo/types.ts` (`FsAdapter`), `src/core/repo/initialize.ts` (`detectRepositories`, `readProject`), `src/core/repo/portable.ts`, `src/core/repo/projectConfig.ts`, `src/core/commands/repository.ts` (`projectView`, `setDefinitionOfDone`), `src/core/commandSchemas.ts`, `src/core/commands/capabilities.ts`, `src/core/authz.ts`, `src/mcp/tools/discovery.ts`, `src/shared/domain/views.ts`, `src/core/context.ts` and where `Ctx` is built in `src/core/workspace.ts`.

## Tests
- `src/core/repo/gameDetection.test.ts`: Unity at the root and in a subfolder with its version; Unreal `.uproject` with `EngineAssociation`; Godot wins over a `.csproj`; Unity needs both markers; `three` dependency → low confidence; no signals → null; heavy folders are never read (fake FS records reads).
- Extend `src/core/commands/definitionOfDone.test.ts` or add `src/core/commands/gamedevSkills.test.ts`: set On/Off/Auto in a single repository and per repository, unknown `repo` refused, Auto removes the key, capability enforced, `get_project` shows `active`.
- `src/core/gamedevGuidance.test.ts`: null when inactive; paths and engine named; multi-repository listing.


Acceptance:
- c1: `detectGameEngine` identifies Unreal (with EngineAssociation) and Unity (with m_EditorVersion) at the root and one level down, applies the upstream disambiguation rules, and never reads inside the skipped heavy folders (unit tests).
- c2: `set_gamedev_skills` stores On/Off in project.json for a single repository and per repository, Auto removes the key, and an unauthorised role is refused (tests).
- c3: `get_project` reports setting, detection and active per project or repository.
- c4: `gamedevGuidance` returns null when nothing is active and otherwise names engine, version, router path and the subordination rule (tests).

### DM-641 (Sprint 1, null): Add the gamedev section to every hosted chat's instructions in game folders

## Context
Every hosted chat (Claude, Codex, Cursor, OMP/Skitarii, Autonomous, custom; plain chats, orchestrator Start run, Kanban Play, Linear transfer) gets its instructions from `terminalInstructions` in `src/main/terminals/terminalFiles.ts`, written by `writeTerminalFiles` (called from `src/main/terminals/terminalSessions.ts:436`). Each provider kind already receives that file (flag, pasted text or `{instructions}` placeholder), so one section covers them all.

## In scope
- `InstructionOptions`/`WriteOptions` gain an optional `gamedev?: string` (the Markdown from `gamedevGuidance`); `terminalInstructions` appends it after the collaboration policy and before task-specific guidance.
- `terminalSessions.ts` computes it at each start/resume for a chat **of a folder**: read the project's gamedev state through the folder's workspace (the `get_project` view from the detection ticket, via the workspace pool) and the pack root from `gamedevPackRoot` (vendoring ticket) fed from `bootstrap.ts` like the Skitarii extension path. A resumed chat gets the current state. Project-less chats (`reach` set) get none.
- A missing pack folder (development without the resource) logs once and omits the section; it never blocks a launch.

## Out of scope
Execution packets; the desktop card.

## Source locations
`src/main/terminals/terminalFiles.ts` (`terminalInstructions`, `writeTerminalFiles`), `src/main/terminals/terminalSessions.ts` (~436), `src/main/desktop/bootstrap.ts` (~325, `skitariiExtensionPath` wiring), `src/main/desktop/workspacePool.ts`, `src/main/terminals/__mocks__/terminalSessionsRig.ts`.

## Tests
- Extend `src/main/terminals/terminalFiles.test.ts`: the section appears once with the router path when `gamedev` is given, and is absent otherwise.
- Extend a `terminalSessions` test (`terminalSessions.firstPrompt.test.ts` rig or a new `terminalSessions.gamedev.test.ts`): a folder chat in a fixture Unity folder writes the section; a project-less chat and a non-game folder do not; a missing pack root omits it without failing the start.


Acceptance:
- c1: A chat started in a folder with an active gamedev state has the `## Video game project` section in its instructions file, for every provider kind (unit test over the instructions builder).
- c2: Non-game folders, Off overrides and project-less chats get no section, and a missing pack folder never blocks a launch (tests).

### DM-642 (Sprint 1, null): Carry gamedev guidance in ticket and card execution packets and teach the role guides

## Context
Workers and reviewers an orchestrator spawns as subagents never see the chat instructions file; they get only the execution packet. The packet is built in the CLI/MCP process, so the pack root must reach `openWorkspace` there.

## In scope
- `OpenWorkspaceOptions` (`src/core/workspace.ts:40`) gains `gamedevPackRoot?: string`; `src/cli/main.ts` (~358) and `src/mcp/main.ts` (~309) pass `gamedevPackRoot` resolved from `process.resourcesPath` when defined, else the development path (resolver from the vendoring ticket); the desktop workspace pool passes the main-process value.
- `ExecutionPacket` (`src/shared/domain/views.ts:636`) and `KanbanPacket` (`src/shared/domain/kanban.ts:105`) gain an optional `gamedev?: { instructions: string }` built with `gamedevGuidance` from `ctx.gamedev(repo)`: a work ticket uses its `repository` (folder of repositories) or the project; an acceptance node lists every touched repository that is active; a Kanban card uses the folder. Absent when nothing is active or the pack root is unknown. Builders: `executionPacket` (`src/core/services/attempts.ts` ~382) and `packetOf` (`src/core/services/kanban/attempts.ts` ~285). Keep the packet's existing fields and hashes unchanged.
- Role guides: `skills/orchestrator.md` (§2 execution loop and §8 Kanban): when a packet has `gamedev`, include its instructions verbatim in the worker's and reviewer's task text; `skills/worker.md` and `skills/reviewer.md`: read and follow `gamedev.instructions` before working or reviewing game code. Bump `SKILLS_VERSION` the way the repo does for guide changes (find it with `grep -rn SKILLS_VERSION src`).

## Out of scope
Chats (separate ticket); the desktop card.

## Source locations
`src/core/workspace.ts`, `src/cli/main.ts`, `src/mcp/main.ts`, `src/main/desktop/workspacePool.ts`, `src/core/services/attempts.ts`, `src/core/services/kanban/attempts.ts`, `src/shared/domain/views.ts`, `src/shared/domain/kanban.ts`, `skills/orchestrator.md`, `skills/worker.md`, `skills/reviewer.md`, `src/mcp/skills.test.ts`.

## Tests
- Extend `src/core/commands/execution.test.ts` (or `src/core/services/attempts.test.ts`): a claim in a fixture Unity project returns `gamedev.instructions` naming Unity and the router; a non-game project and an Off override return no `gamedev`; a folder of repositories uses the ticket's repository.
- Extend `src/core/commands/kanban.test.ts`: a card claim in a game folder carries `gamedev`.
- Extend `src/mcp/skills.test.ts` for the new guide phrases.


Acceptance:
- c1: `claim_ticket` and the Kanban card claim return `gamedev.instructions` in an active game folder (per repository in a folder of repositories) and omit it otherwise (tests).
- c2: The CLI started with ELECTRON_RUN_AS_NODE in the packaged layout and the development MCP server both resolve the pack root (unit test over the resolver inputs).
- c3: The orchestrator, worker and reviewer guides tell agents to pass on and follow `gamedev.instructions`, and the skills tests cover the phrases.

### DM-643 (Sprint 1, null): Show the gamedev detection and Auto/On/Off override on the folder page

## In scope
- `src/renderer/src/home/GamedevCard.tsx` (new) rendered in `FolderHome.tsx` next to `RepositoriesCard`: per project (or per repository in a folder of repositories) "Video game: <Engine> <version> (<signal>)" or "Not detected", a three-way Auto / On / Off control that calls `set_gamedev_skills`, and the pack version from `SOURCE.json` ("gamedev skills v2.0.0"). Low-confidence web detections say so ("three.js dependency; set Off if this is not a game").
- Wire it through the same IPC path the Definition of Done editor in `RepositoriesCard.tsx` uses (find its preload and handler chain from `src/preload/index.ts`); expose the pack version through a small read-only handler fed by `readPackSource`.
- Fakes: `src/renderer/src/__mocks__/fakeDm.ts` and `src/renderer/src/epic/__mocks__/fakeBackend.ts`.

## Source locations
`src/renderer/src/home/FolderHome.tsx`, `src/renderer/src/home/RepositoriesCard.tsx` (+ test), `src/preload/index.ts`, `src/main/desktop/handlers.ts`, `src/main/desktop/ipc.ts`, `src/renderer/src/__mocks__/fakeDm.ts`.

## Tests
- `src/renderer/src/home/GamedevCard.test.tsx`: detected Unity shows engine and version; switching to Off calls the command and re-renders; folder of repositories lists each repository; low-confidence hint shown.


Acceptance:
- c1: The folder page shows the detected engine, version and signal (or Not detected) and the pack version for each project or repository (component test).
- c2: Choosing Auto, On or Off calls `set_gamedev_skills` and the card reflects the stored setting (component test).

### DM-644 (Sprint 1, null): Document gamedev skills injection and the pack refresh procedure

## In scope
- `docs/runbooks/gamedev-skills.md` (new; follow `docs/runbooks/multi-repo-folders.md`): what is detected and how (table of signals), the override, what each agent kind receives, where the pack lives in dev and packaged builds, how to refresh it (`node scripts/sync-gamedev-skills.mjs --tag vX --commit <sha>`, review the diff, update THIRD_PARTY_NOTICES), and the trust note (third-party text, pinned and reviewed).
- `docs/architecture.md`: a short section on project-type detection and the packet `gamedev` field.
- `README.md`: one line in the feature list linking the runbook.

## Tests
None: documentation only.


Acceptance:
- c1: The runbook explains detection, override, delivery per agent kind and the refresh procedure with the exact script command.
- c2: architecture.md and README.md link to it.

### DM-637 (Sprint 2, acceptance): Sprint 2 acceptance



## Product deployment responsibility
### Human checkpoint
Install the named artifact on the GPU machine. In an isolated Unity or Unreal project, open the Artis tools, confirm only the setup you want, then ask Artis to create and import a rigged character with a walk loop. Play the loop in the editor and check the turnaround renders.

### Agent rollout evidence
After Capabilities completion and the existing GPU/toolchain feasibility gates, verify the published packaged release on the GPU machine, not only a dev tree. Inventory the Skitarii extension package directory, package manifest, entrypoint, agents/skitarii-artis, skills, bpy helpers and referenced files; OMP must discover actual shipped agent/skills and per-chat MCP overlay. Preserve existing extension behavior and prove game-only enabled servers, no non-game leakage or secret disclosure. After the person gives existing tool/editor/credential consent, demonstrate fresh UE 5.8 and Unity 6.3 projects: install/probe pins, open Blender, rig/model/retarget/clean/import through the official connections, and attach renders plus reviewer notes. Verify Tripo per-chat cap and optional UniRig unavailable behavior without making optional UniRig mandatory. Native/GPU/editor proof cannot be replaced by packaging CI. Confirm release inclusion for resources/extension-only changes against the changed-path gate; preserve the selected toolchain and all nine investigation answers. Publish and confirm the containing release revision before checkpoint; give the person its exact version and installation/check instructions. Agent packaged verification may use an isolated runtime; the person controls their main install/restart at checkpoint, especially when restart would terminate the host. Run the project Definition of Done once on the combined sprint increment; independently map every existing covers criterion to actual evidence, inspect screenshots and obtain independent screenshot review. Record the tested/integrated revisions and the containing release/artifact/runtime identity alongside shared rollout receipts. No self-checkpoint approval, human credential entry or host restart.


## Sprint delivery before checkpoint
After combined verification, open the sprint PR, resolve required CI failures, merge protected main and follow the Deployment alignment rollout/evidence rules in the rationale. Confirm the published release contains this merged increment, then report its exact version/artifact and the sprint deploymentVerification steps for the person. For a docs-only decision sprint record merged report URL and observed release skip instead. Source build/version is not installed-release proof. Person alone controls checkpoint/consent/restart; do not restart this live host. Missing required native or rollout proof stays unmet.

Acceptance:
- c1: docs/decisions/0007-skitarii-artis-toolchain.md exists with all nine answers, and its recommendations match what the sprint's tickets implemented (reviewer cross-check noted in evidence).
- c2: On the GPU machine, a Skitarii chat in the fresh UE project shows Blender and Unreal MCP servers in `/mcp list`, and a Skitarii chat in this repository shows neither (captures attached).
- c3: On the GPU machine, the folder page shows uv, Blender and mcp-for-blender installed with versions, and "Open Blender for Artis" starts Blender with the MCP connected (screenshot attached).
- c4: With Tripo enabled and a cap of 1, Artis generates one base mesh logged in ArtStaging/provenance.json and the second request is refused with the cap message (evidence attached).
- c5: In the fresh UE 5.8 and Unity 6.3 projects, the editor connection is set up from the card after the shown project-file edit, and Artis imports an FBX into /Game/ArtStaging and Assets/ArtStaging respectively (engine screenshots attached).
- c6: End-to-end on the GPU machine: Artis builds a character from a Poly Haven or Tripo base, Rigify-rigs it, and attaches front, three-quarter and side renders taken before export (renders attached).
- c7: The same character plays a retargeted CMU BVH walk cycle as an in-place loop in both engines without visible popping at the loop seam (engine viewport screenshots or short capture attached).
- c8: Optional: if UniRig was accepted, a non-humanoid sample rigged by unirig-rig deforms correctly in a Blender render (render attached); otherwise noted as not delivered.
- c9: In an OMP orchestrator run on a scratch epic with a `3d-art` ticket, the orchestrator spawns `skitarii-artis` for it (transcript excerpt attached).

### DM-645 (Sprint 2, null): Investigate the Artis toolchain on the GPU machine and record exact commands and pins

## Context
Sprint 2 depends on several unverified behaviours. This bounded investigation runs on the person's main Windows machine (NVIDIA GPU, over 8 GB VRAM) and produces a decision record that every other Sprint 2 ticket builds on. No product code.

## Questions to answer, each with the command run and its observed output
1. **OMP extension package.** Does `omp -e <dir>` with a `package.json` declaring `omp.extensions: ["./index.ts"]` load today's Skitarii extension unchanged *and* discover `<dir>/agents/*.md` and `<dir>/skills/*/SKILL.md`? Does a second `-e <per-chat-dir>` holding only `.mcp.json` add MCP servers for that launch without touching `~/.omp` or the repository? Do task subagents (`skitarii-artis`) see the parent session's MCP tools? What does an unmapped role alias (`model: "@artis"`) do, and does a list `["@artis", "@default"]` fall back? Can `advisor: "@vision"` be used for screenshot critique? (OMP docs: task-agent discovery, mcp-config, authoring-extensions.)
2. **mcp-for-blender.** Pin a version. Blender versions supported (4.5 LTS / 5.x). How the addon is installed and enabled non-interactively (`blender --background --python-expr` with `bpy.ops.preferences.addon_install`/extension install, or copying into the user scripts folder), and how its socket server is started automatically on Blender launch. The `uvx` command line for the MCP server and its environment variables. Viewport/camera capture tool names.
3. **Blender install.** Portable zip URL and SHA-256 for the pinned version; whether an app-owned portable Blender can be launched with an isolated config (`BLENDER_USER_CONFIG`/`BLENDER_USER_SCRIPTS`) so the person's own Blender settings stay untouched; detection of an existing install (registry, `winget list`, PATH).
4. **uv.** Pinned standalone release and checksum; app-owned install location; `uv tool` isolation so the MCP servers do not touch the person's Python.
5. **tripo-mcp.** Pin; how the API key is passed (env var name); how a generation is identified so the app can count generations per chat for the cap.
6. **Unreal MCP (UE 5.8).** Plugin name; enabling it in a `.uproject` (`Plugins` array) and any project settings; transport and port; how an agent connects; whether FBX import into `/Game/ArtStaging` works through it.
7. **Unity CLI.** Install method and pin; `com.unity.pipeline` setup command and what it writes to `Packages/manifest.json`; how an agent imports a model and makes a prefab from `Assets/ArtStaging/` (CLI command surface).
8. **UniRig on WSL2.** Whether WSL2 + CUDA is available on the machine; the pinned commit, Python, PyTorch, spconv, flash-attn versions that install; model weight download size; one end-to-end run on a sample `.glb`.
9. **Capability engine fit.** Read the completed Capabilities epic's descriptor type and installer; list the exact additions needed for archive downloads and `uv tool` packages and for an optional `mcpServer` spec on a descriptor.

## Output
`docs/decisions/0007-skitarii-artis-toolchain.md` (follow `docs/decisions/0006-image-attachments.md`): one section per question with commands, pins, checksums, results, and a recommendation; anything that failed is stated as failed with the error. Add a comment on the epic summarising any finding that changes a Sprint 2 ticket.

## Tests
None: investigation; the decision record carries the evidence.


## Feasibility decision and operation limits
- On the named GPU host, record tool versions, fixture ownership/scope and existing consent before probes. Maximum 180 minutes of active investigation, 25 minutes per native probe; no paid calls or purchases in this investigation. Do not extend a limit retroactively. Record the command, observed result and elapsed time. Stop only probe-owned processes and remove only isolated probe output; preserve sanitized failure logs.
- GO: The OMP package/overlay and required Blender plus both official editor workflows are demonstrated on the target host; approved install sources and pins are reproducible. An unsupported optional UniRig configuration is reported separately and does not block GO.
- NO-GO: A required probe fails, is inconclusive, times out, lacks consent or cannot be reproduced. Record the failed prerequisite and evidence in the decision record; do not mark the prerequisite Accepted or dispatch its dependents. The orchestrator decides whether to correct within scope or replan; optional failure cannot relax required scope.

Acceptance:
- c1: docs/decisions/0007-skitarii-artis-toolchain.md answers all nine questions with the command run and observed output, pins and checksums.
- c2: The OMP extension-package and per-launch MCP behaviour is demonstrated on OMP with a captured session log, or recorded as not working with the error.
- c3: Blender with mcp-for-blender is shown connected (a scene query answered) and a viewport capture image is attached as evidence.
- c4: UniRig on WSL2 is recorded as working (one rigged sample) or not, with the failing step.

### DM-646 (Sprint 2, null): Ship the Skitarii extension as an OMP package with per-chat MCP servers for game folders

## Context
Today an OMP chat is launched with `-e <resources>/skitarii/extension/index.ts`, a file entry point, so OMP scans no `agents/` or `skills/` beside it. Artis needs both, and needs MCP servers (Blender, Tripo, editor connections) only in game folders where those capabilities are on. Follow the mechanism the investigation (`docs/decisions/0007-skitarii-artis-toolchain.md`) verified.

## In scope
- Turn `resources/skitarii/extension/` into a package directory (`package.json` with `omp.extensions`), keep `index.ts` behaviour identical, add empty `agents/` and `skills/` folders the next tickets fill, and change `skitariiExtensionPath` to return the directory.
- Per-chat MCP delivery: for an OMP chat of a folder whose gamedev state is active, write a per-chat overlay (under `userData/agents/omp/<chatId>/`, next to `config.yml` from `ompFilePaths`) holding the MCP servers of the capabilities enabled for that folder, and pass it with the verified flag. Capability descriptors gain an optional `mcpServer` spec (command, args, env from the secret store) in the Capabilities engine. Non-game folders and folders without such capabilities get no overlay.
- `terminalLaunchSpec` (`omp` kind) passes the extra `-e`; tests assert argv.

## Source locations
`resources/skitarii/extension/` (`index.ts`, `skitarii.ts`, `voice.ts`, `omp-registry.d.ts`), `src/main/terminals/ompSkitariiExtension.ts`, `src/main/terminals/ompSession.ts` (`ompFilePaths`, `OMP_CONFIG_OVERLAY`), `src/main/terminals/terminalLaunchSpec.ts`, `src/main/terminals/terminalSessions.ts`, `package.json` (`build.extraResources`, `lint` script covering `resources/skitarii/extension`). The capability engine (descriptor type, installer, probe, managed process, per-folder enablement, instruction delivery, folder-page card) is built by the **Capabilities** epic `ep_01m798d4xrx42x7zzsrxpk8w2k`, which must be completed before this sprint starts. Its module paths do not exist at planning time: locate them from that epic's accepted tickets (`get_epic`, `list_tickets`, the attempts' `changedFiles`) and follow the portless registration as the neighbouring pattern.

## Tests
- Extend `src/main/terminals/terminalLaunchSpec.test.ts`: OMP argv includes the package directory, and the per-chat overlay only in an active game folder with an enabled MCP capability.
- `ompSkitariiExtension.test.ts`: packaged/dev directory paths.
- A unit test for the overlay writer: servers come from enabled capabilities only; secrets are referenced from the secret store, not written in clear text to the overlay when the verified mechanism allows env indirection (otherwise the file is written private, mode 0600, like the instructions file).


Acceptance:
- c1: An OMP chat launches with the Skitarii extension as a package directory and the existing Skitarii look and tools still work (launch test plus a manual OMP start recorded in evidence).
- c2: In a game folder with an MCP-bearing capability enabled, the chat's MCP list contains that server and a non-game folder's chat does not (unit tests; `/mcp list` capture in evidence).
- c3: Secrets reach MCP servers without being committed or written outside private per-chat files (test).

### DM-647 (Sprint 2, null): Register Blender, uv and mcp-for-blender as capabilities with install and setup

## Context
Artis is MCP first: it needs a running Blender with the `mcp-for-blender` addon and the MCP server launched with `uvx`. When missing, the app installs and sets them up after the person confirms. Exact pins, URLs, checksums and setup commands come from `docs/decisions/0007-skitarii-artis-toolchain.md`.

## In scope
- Extend capability descriptors with two install sources: **archive download** (pinned URL + SHA-256, extracted into the app-owned capability folder; Blender portable) and **uv tool** (pinned package version installed with the app-owned `uv` into an isolated tool dir; `mcp-for-blender`).
- Register `uv`, `blender` (detect an existing install first; offer the portable install only when none is found; isolated user config for the app-owned copy) and `mcp-for-blender` (installs the server, installs and enables the addon in the chosen Blender, sets its server to start with Blender; declares its `mcpServer` spec for per-chat delivery).
- A folder-page action "Open Blender for Artis" that starts the chosen Blender with the addon server running, as a managed process with Stop.
- Disclosure text for each install (download sizes, what is written where).

## Source locations
The capability engine (descriptor type, installer, probe, managed process, per-folder enablement, instruction delivery, folder-page card) is built by the **Capabilities** epic `ep_01m798d4xrx42x7zzsrxpk8w2k`, which must be completed before this sprint starts. Its module paths do not exist at planning time: locate them from that epic's accepted tickets (`get_epic`, `list_tickets`, the attempts' `changedFiles`) and follow the portless registration as the neighbouring pattern. Also `src/main/terminals/ompSession.ts` for how per-chat files are laid out and `docs/decisions/0007-skitarii-artis-toolchain.md`.

## Tests
- Descriptor/installer unit tests for archive (checksum mismatch refused, extraction confined to the capability folder, symlink/escape refused) and uv-tool sources (pinned version passed, isolated dir).
- Registration tests: existing Blender detected and preferred; addon setup command built with the pinned version; `mcpServer` spec present.


Acceptance:
- c1: In an isolated installer test with no Blender, an explicit accepted confirmation installs pinned uv, portable Blender and mcp-for-blender and exposes each installed version; declining changes nothing. Actual GPU-native confirmation and screenshot are verified at sprint acceptance.
- c2: With an existing Blender, the app installs/enables the addon there instead of a second Blender (installer test and agent-observed native path at sprint acceptance).
- c3: Open Blender for Artis starts a managed Blender with the MCP socket listening; Stop ends its owned process (managed-process test and agent-observed native proof at sprint acceptance).
- c4: Archive and uv-tool installers refuse checksum mismatches and paths outside the capability folder (unit tests).

### DM-648 (Sprint 2, null): Register Tripo as a per-folder capability with a stored key and a per-chat generation cap

## In scope
- Register `tripo-mcp` (uv-tool source from the Blender ticket; pin from the decision record) with an `mcpServer` spec whose API key comes from the app's secret store (`src/core/storedSecrets.ts` pattern), never the repository.
- Off until the person enables it for a folder and enters the key; a per-chat **generation cap** set on the capability (default 5) that the app enforces: the per-chat MCP overlay passes the remaining budget, or a thin app-owned proxy counts generation calls, whichever the decision record shows is enforceable. The agent sees a clear refusal at the cap.
- Disclosure: generations spend Tripo credits.

## Source locations
The capability engine (descriptor type, installer, probe, managed process, per-folder enablement, instruction delivery, folder-page card) is built by the **Capabilities** epic `ep_01m798d4xrx42x7zzsrxpk8w2k`, which must be completed before this sprint starts. Its module paths do not exist at planning time: locate them from that epic's accepted tickets (`get_epic`, `list_tickets`, the attempts' `changedFiles`) and follow the portless registration as the neighbouring pattern. `src/core/storedSecrets.ts`, the per-chat overlay writer from the extension-package ticket.

## Tests
- Key stored and read through the secret store only; overlay references it without clear text in tracked files.
- Cap: the (N+1)th generation in one chat is refused; a new chat starts at zero.


Acceptance:
- c1: Tripo is off by default; enabling it requires a key, which is kept only in the app's secret store (test).
- c2: The per-chat cap refuses the generation after the limit with a message the agent can read (test; manual evidence of one real generation on the GPU machine).

### DM-649 (Sprint 2, null): Set up the official Unreal MCP and Unity CLI connections per project after confirmation

## In scope
- Register two capabilities using the decision record's commands: **Unreal MCP** (UE 5.8+): a per-project action that, after the person confirms the exact edit, adds the plugin to the `.uproject` `Plugins` array and any required config, and declares the `mcpServer` spec Artis connects through; **Unity CLI**: install the pinned CLI and, per project after confirmation, run the Pipeline package setup (`com.unity.pipeline` into `Packages/manifest.json`).
- Use the detection ticket's result to offer only the matching engine's action on the Gamedev card; show the diff of the project file before applying; a Revert action restores the prior file content.
- Staging conventions recorded for the skills: Unity `Assets/ArtStaging/`, Unreal `/Game/ArtStaging` (source FBX in `SourceArt/ArtStaging/`).

## Source locations
The capability engine (descriptor type, installer, probe, managed process, per-folder enablement, instruction delivery, folder-page card) is built by the **Capabilities** epic `ep_01m798d4xrx42x7zzsrxpk8w2k`, which must be completed before this sprint starts. Its module paths do not exist at planning time: locate them from that epic's accepted tickets (`get_epic`, `list_tickets`, the attempts' `changedFiles`) and follow the portless registration as the neighbouring pattern. `src/renderer/src/home/GamedevCard.tsx` (Sprint 1), `src/core/repo/gameDetection.ts` (Sprint 1).

## Tests
- `.uproject` edit: plugin added once, other JSON preserved, revert restores bytes (unit test on fixtures).
- `manifest.json` edit/revert the same way.
- The card offers only the detected engine's action (component test).


Acceptance:
- c1: In a fresh UE 5.8 project the person confirms the shown edit and an agent can reach the editor through Unreal MCP (evidence: tool listing and one editor query captured on the GPU machine).
- c2: In a fresh Unity 6.3 project the person confirms setup and an agent can run a Unity CLI editor command against the open project (evidence captured).
- c3: Project-file edits are shown before applying and revert restores the original bytes (unit tests).

### DM-650 (Sprint 2, null): Write the skitarii-artis agent and its Blender modelling, rigging and sourcing skills

## Context
The agent and skills ship inside the Skitarii extension package (`resources/skitarii/extension/agents/` and `skills/`), never in the person's `.omp/`. Engine choice comes from the gamedev paragraph (detected engine).

## In scope
- `agents/skitarii-artis.md`: name `skitarii-artis`; description for 3D modelling, rigging, animation and engine import; `model` role alias `@artis` with the fallback the decision record verified; `advisor` `@vision` for render critique if verified; tools including the Blender, Tripo and editor MCP tools; `autoloadSkills` for the skills below. System prompt: MCP first; never hand-author vertex arrays, weight arrays or raw keyframe curves; scratch work in the staging folders; every action ends with the self-check loop.
- `skills/artis-blender-pipeline/SKILL.md`: scene inspection, kitbashing from bases, **export invariants** (apply location/rotation/scale; manifold check; `normals_make_consistent` outside), **mandatory visual self-check**: after any mesh, rig or pose change, render front, three-quarter and side views (viewport capture via MCP, falling back to a camera render), inspect them for clipping, bad deformation and flipped normals, fix and re-render before export; attach the final turnaround to evidence with `add_attachment`. **Engine presets**: Unity FBX (-Z forward, Y up, Apply Scalings FBX Units Scale, Add Leaf Bones off) and Unreal FBX (X forward, Z up, scale for centimetres per the decision record, leaf bones off, smoothing faces); import through the editor connection into the staging folders.
- `skills/artis-rigging/SKILL.md`: Rigify metarig selection (human, quadruped, bird, etc.), scaling to the mesh bounding box, `bpy.ops.pose.rigify_generate()`, `ARMATURE_AUTO` parenting, BONE parenting for hard-surface parts, weight sanity checks via the render loop; UniRig as an alternative only when that capability is on.
- `skills/artis-asset-sourcing/SKILL.md`: Poly Haven (CC0) and Tripo (respect the cap); every imported or generated asset logged to `ArtStaging/provenance.json` (source, URL or generation id, licence, date), following the pack's `create-game-assets/references/provenance.md`.
- Small bpy helper scripts under each skill's `scripts/` that the agent runs through the MCP's Python execution (turnaround render, transform/normal normalisation, engine export presets).

## Source locations
`resources/skitarii/extension/` (package from the extension ticket), `resources/gamedev-skills/skills/disciplines/create-game-assets/references/provenance.md`, `docs/decisions/0007-skitarii-artis-toolchain.md`.

## Tests
- A vitest test that parses every shipped `agents/*.md` and `skills/*/SKILL.md` frontmatter (name, description present; names unique; autoloaded skills exist).
- Python `unittest` for pure helpers in the scripts (preset tables, axis/scale mapping), run with `python -m unittest` and named in evidence; bpy-dependent scripts are exercised in the acceptance smoke.


Acceptance:
- c1: OMP lists `skitarii-artis` as a task agent in a Skitarii chat and it autoloads its skills (evidence: agent list capture).
- c2: The pipeline skill states the export invariants, both engine presets and the mandatory front/three-quarter/side self-check with evidence attachment.
- c3: Frontmatter test and the Python helper unit tests pass.

### DM-651 (Sprint 2, null): Build the deterministic bpy retarget and animation cleanup pipeline and its skills

## Context
The person's `skill-rig-retarget` and `skill-anim-cleanup` serve every mocap source (CMU BVH, Mixamo FBX downloads, and Sprint 3's harvested clips). Inputs are files the person drops into a folder; nothing is downloaded by the agent here.

## In scope
- `skills/artis-rig-retarget/` in the Skitarii extension: **canonical bone dictionary** (pelvis, spine chain, neck/head, clavicle/upperarm/forearm/hand, thigh/calf/foot/toe, plus quadruped set) with fuzzy name matching (`Bip01_Spine1`, `spine_02`, `mixamorig:Spine1`, Unreal `pelvis`/`spine_01`) combined with hierarchy/position matching; **rest-pose alignment** of the target to the source's frame-0 reference before binding; **constraint bake**: COPY_ROTATION on limbs, COPY_LOCATION + COPY_ROTATION on root/hips, `bpy.ops.nla.bake()` over the frame range, strip the source armature; a mapping report for the reviewer.
- `skills/artis-anim-cleanup/`: root motion either extracted onto a dedicated root bone or removed for in-place loops (horizontal axes per Blender and per engine convention); loop seam stabilisation blending the last 3–5 frames' rotations into frame 0; keyframe decimation (`clean` with error threshold 0.001) that preserves marked anticipation/impact frames; output exported with the engine preset.
- Scripts runnable headless (`blender --background --python ... -- args`) and through MCP; the bone-matching core in a pure Python module with no `bpy` import so it is unit-testable.

## Source locations
`resources/skitarii/extension/skills/` (package from the extension ticket); neighbouring skill layout from `artis-blender-pipeline`.

## Tests
- Python `unittest` for the pure bone matcher: Mixamo, CMU BVH, Unreal mannequin and Biped names map to the canonical dictionary; ambiguous names resolved by hierarchy; unmapped bones reported.
- Python `unittest` for loop-seam blending and decimation over synthetic curves (pure math helpers).
- A headless Blender smoke script (`tests/smoke_retarget.py` in the skill) that retargets a bundled tiny BVH onto a Rigify rig and asserts bone count, frame range and no NaN rotations; run on the GPU machine, output in evidence.


Acceptance:
- c1: The pure bone matcher maps Mixamo, CMU BVH, Unreal mannequin and Biped skeletons onto the canonical dictionary (unittest output in evidence).
- c2: The headless smoke retargets a BVH clip onto a Rigify rig with the expected frame range and no NaN rotations (output in evidence).
- c3: Cleanup produces an in-place loop whose first and last frames match within tolerance, and a root-motion variant on a dedicated root bone (unittest plus smoke).

### DM-652 (Sprint 2, null, optional): Register UniRig through WSL2 as an optional auto-rigging capability

## Context
Optional by the person's decision: UniRig needs a CUDA GPU over 8 GB and native Windows installs are fragile, so it runs in WSL2 on the GPU machine. Rigify stays the required path.

## In scope
- Following the decision record's working recipe, register a `unirig` capability: setup creates the WSL2 Python environment at the pinned commit with pinned PyTorch/spconv/flash-attn, downloads weights, and exposes a wrapper command `unirig-rig <in.glb> <out.fbx>` that converts Windows paths for WSL.
- `artis-rigging` already names UniRig as the fallback when the capability is on; add the exact invocation there.
- Disclosure: download size and GPU requirement; the capability reports "unavailable" on machines without WSL2 + CUDA.

## Source locations
The capability engine (descriptor type, installer, probe, managed process, per-folder enablement, instruction delivery, folder-page card) is built by the **Capabilities** epic `ep_01m798d4xrx42x7zzsrxpk8w2k`, which must be completed before this sprint starts. Its module paths do not exist at planning time: locate them from that epic's accepted tickets (`get_epic`, `list_tickets`, the attempts' `changedFiles`) and follow the portless registration as the neighbouring pattern. `resources/skitarii/extension/skills/artis-rigging/SKILL.md`.

## Tests
- Wrapper unit test for Windows→WSL path conversion and argument quoting.
- Probe reports unavailable without WSL2 (mocked).


Acceptance:
- c1: On the GPU machine, setup completes and `unirig-rig` rigs a sample non-humanoid .glb that imports into Blender with a skeleton and weights (evidence: render).
- c2: On a machine without WSL2/CUDA the capability reports unavailable without error (test).

### DM-653 (Sprint 2, null): Route 3d-art tickets to skitarii-artis and document the Artis workflow

## In scope
- `skills/orchestrator.md`: when the orchestrator runs in OMP and a ticket's capability `skills` include `3d-art`, spawn the `skitarii-artis` task agent as its worker (pass the packet including `gamedev`); in other hosts, say Artis is OMP-only and use an ordinary worker. `skills/planner.md`: tag 3D/animation tickets with the `3d-art` skill and ask for turnaround screenshots in acceptance criteria. Bump `SKILLS_VERSION`.
- `docs/runbooks/skitarii-artis.md` (new): capabilities to set up, opening Blender for Artis, mapping the `@artis` and `@vision` roles in OMP's `/model` Roles, engine staging folders, Tripo cap, UniRig optionality, troubleshooting (Blender not connected, editor MCP not reachable).

## Source locations
`skills/orchestrator.md`, `skills/planner.md`, `src/mcp/skills.test.ts`, `docs/runbooks/agents.md` (neighbour).

## Tests
- Extend `src/mcp/skills.test.ts` for the new routing phrases.


Acceptance:
- c1: The orchestrator and planner guides route `3d-art` tickets to `skitarii-artis` in OMP and the skills test covers it.
- c2: The runbook covers setup, role mapping, staging folders, Tripo cap and troubleshooting.

### DM-638 (Sprint 3, acceptance): Sprint 3 acceptance



## Product deployment responsibility
### Human checkpoint
Install the named artifact on the GPU machine. In the isolated project, open the checkpoint’s sample corpus manifest, play the retargeted clip on the project rig and open its validated timing JSON. Follow the runbook’s quarantine demo with its disposable fixture: the supported game build must report the copied path; removing it restores the build.

### Agent rollout evidence
After Sprint 2 approval and the person names owned Unity/Unreal titles, verify the published packaged extension actually includes harvest/combat skills, corpus helper/schema/validator and references. Verify REA/AssetRipper capability pins and app-owned ue-anim-extract distribution exactly as the accepted investigation chose (checksum-pinned release asset or build-on-install); do not assume Deploy publishes additional CLI assets. AssetRipper remains upstream download after confirmation, not redistributed. On the GPU machine demonstrate one extracted clip per owned title, manifest/provenance, retarget/cleanup and a validated combat-timing JSON. Deliberately copy a corpus-derived fixture under Assets/ and Content/ and show quarantine failure with path. Keep person-supplied key handling and prior risk decisions unchanged; no new key-discovery, legal guards or permission grants. Resource/extension-only payload changes require explicit release-inclusion/gate evidence. Attach inspected renders/screenshots and actual Python/.NET/native results; missing native/tooling evidence stays unmet. Publish and confirm the containing release revision before checkpoint; give the person its exact version and installation/check instructions. Agent packaged verification may use an isolated runtime; the person controls their main install/restart at checkpoint, especially when restart would terminate the host. During agent verification, run both engines’ supported clean, contaminated and restored game builds; record exit status, reported paths and packaging outcomes. Run the project Definition of Done once on the combined sprint increment; independently map every existing covers criterion to actual evidence, inspect screenshots and obtain independent screenshot review. Record the tested/integrated revisions and the containing release/artifact/runtime identity alongside shared rollout receipts. No self-checkpoint approval, human credential entry or host restart.


## Sprint delivery before checkpoint
After combined verification, open the sprint PR, resolve required CI failures, merge protected main and follow the Deployment alignment rollout/evidence rules in the rationale. Confirm the published release contains this merged increment, then report its exact version/artifact and the sprint deploymentVerification steps for the person. For a docs-only decision sprint record merged report URL and observed release skip instead. Source build/version is not installed-release proof. Person alone controls checkpoint/consent/restart; do not restart this live host. Missing required native or rollout proof stays unmet.

Acceptance:
- c1: docs/decisions/0008-animation-harvest-toolchain.md exists and its pins match the installed REA, AssetRipper and ue-anim-extract versions (version outputs in evidence).
- c2: On the GPU machine REA and AssetRipper install from the app and a Skitarii chat in the game folder lists REA tools (captures attached).
- c3: ue-anim-extract exports one animation from the person's owned Unreal title into reference_corpus/ (command output and file listing attached).
- c4: On isolated Unity 6.3 and UE 5.8 fixtures, a clean supported game build succeeds. Copy a manifest-listed derived fixture into Assets/ or Content/ and rerun each supported build: it fails before packaging and names the offending path. Artis export and import likewise refuse the contaminated tree. Removing the file restores the clean build. Preserve CLI exit status, native build logs and artifact results for both engines.
- c5: One clip from the owned Unity title and one from the owned Unreal title are in reference_corpus/ with manifest entries and play retargeted on the project's Rigify rig (renders attached).
- c6: One `reference_corpus/timing/<move>.json` for a chosen attack validates with validate.mjs and cites evidence per value (file and validator output attached).
- c7: docs/runbooks/animation-harvest.md walks through the flow used for the two clips above, including the risk section (reviewer confirms by following it).

### DM-654 (Sprint 3, null): Investigate REA, AssetRipper and a CUE4Parse CLI on the GPU machine

## Context
Bounded investigation on the person's main machine with games the person owns (the person chooses one Unity title and one Unreal title). No product code.

## Questions
1. **REA**: pinned version (`morluto/rea`), install (npm), Ghidra backend on Windows (Java version, Ghidra pin), MCP server command; which tools locate a file-loading routine and inspect a memory buffer; context cost of a typical session.
2. **AssetRipper**: pinned release, headless/CLI invocation that exports AnimationClips and Avatars from a Unity title's `*_Data` folder to `.anim`/FBX/glTF; output layout.
3. **CUE4Parse**: library version, .NET SDK version, a minimal console program that mounts a UE4/UE5 game's paks (with an optional person-supplied key file for encrypted paks), lists `UAnimSequence`/`USkeleton`, and exports through CUE4Parse-Conversion to glTF or psk/psa; how the app should distribute it (prebuilt single-file release asset vs build-on-install).
4. **Corpus**: confirm `reference_corpus/` sizes for one character's clip set; manifest fields needed.

## Output
`docs/decisions/0008-animation-harvest-toolchain.md` with commands, pins, checksums and results; a comment on the epic listing Sprint 3 changes.

## Tests
None: investigation.


## Feasibility decision and operation limits
- On the named GPU host, record tool versions, fixture ownership/scope and existing consent before probes. Maximum 120 minutes of active investigation, 30 minutes per native probe; no paid calls or purchases in this investigation. Do not extend a limit retroactively. Record the command, observed result and elapsed time. Stop only probe-owned processes and remove only isolated probe output; preserve sanitized failure logs.
- GO: The consented fixture or owned-title probes demonstrate the required Unity and Unreal clip export, a usable timing-data evidence path, and one reproducible distribution option with pins; otherwise do not unlock dependent implementation.
- NO-GO: A required probe fails, is inconclusive, times out, lacks consent or cannot be reproduced. Record the failed prerequisite and evidence in the decision record; do not mark the prerequisite Accepted or dispatch its dependents. The orchestrator decides whether to correct within scope or replan; optional failure cannot relax required scope.

Acceptance:
- c1: docs/decisions/0008-animation-harvest-toolchain.md records REA, AssetRipper and CUE4Parse commands, pins and observed results on the person's owned titles.
- c2: One clip from a Unity title and one from an Unreal title are shown exported to a standard format (file listing in evidence).
- c3: The CUE4Parse CLI distribution choice is recorded with its reason.

### DM-655 (Sprint 3, null): Register REA and AssetRipper as capabilities

## In scope
- `rea` (npm source; its MCP server declared as `mcpServer` so it reaches Skitarii chats in game folders through the per-chat overlay) with the Ghidra backend dependency from the decision record (archive source with checksum; Java runtime as recorded).
- `assetripper` (archive source, pinned release, headless command). GPL-3.0: downloaded from upstream on the person's confirmation, not redistributed in the app; disclosure says so.

## Source locations
The capability engine (descriptor type, installer, probe, managed process, per-folder enablement, instruction delivery, folder-page card) is built by the **Capabilities** epic `ep_01m798d4xrx42x7zzsrxpk8w2k`, which must be completed before this sprint starts. Its module paths do not exist at planning time: locate them from that epic's accepted tickets (`get_epic`, `list_tickets`, the attempts' `changedFiles`) and follow the portless registration as the neighbouring pattern. `docs/decisions/0008-animation-harvest-toolchain.md`.

## Tests
- Registration tests: pins, checksums, `mcpServer` spec for REA, headless command line for AssetRipper.


Acceptance:
- c1: REA and AssetRipper install from the app after confirmation and show their versions (evidence on the GPU machine).
- c2: In a game folder a Skitarii chat lists REA's MCP tools (capture).

### DM-656 (Sprint 3, null): Build the app-owned CUE4Parse CLI that exports Unreal animations

## Context
UEViewer covers UE1–4 only and the existing FModel CLI is an immature third-party fork, so the app owns a small CLI over CUE4Parse. Distribution follows `docs/decisions/0008-animation-harvest-toolchain.md`.

## In scope
- `tools/ue-anim-extract/` (new .NET console project, pinned SDK and CUE4Parse/CUE4Parse-Conversion versions): `list <gameDir> [--aes-key-file f]` prints skeletons and animation sequences as JSON; `export <gameDir> <assetPath...> --out <dir> [--format gltf|psa]` exports them. It accepts a key file the person supplies; it has no key discovery.
- Packaging per the decision (prebuilt release asset with checksum, or build on install) and a capability registration `ue-anim-extract`.
- Licence notices for CUE4Parse in `THIRD_PARTY_NOTICES.md` when the binary is redistributed.

## Source locations
New folder `tools/ue-anim-extract/` (no neighbour; follow the decision record). The capability engine (descriptor type, installer, probe, managed process, per-folder enablement, instruction delivery, folder-page card) is built by the **Capabilities** epic `ep_01m798d4xrx42x7zzsrxpk8w2k`, which must be completed before this sprint starts. Its module paths do not exist at planning time: locate them from that epic's accepted tickets (`get_epic`, `list_tickets`, the attempts' `changedFiles`) and follow the portless registration as the neighbouring pattern. `THIRD_PARTY_NOTICES.md`.

## Tests
- .NET unit tests (`dotnet test`) for argument parsing and JSON listing shape over a stub provider.
- A manual run against the person's owned UE title exporting one clip (evidence).


Acceptance:
- c1: `ue-anim-extract list` and `export` work on the person's owned UE title and produce a glTF or psa clip (evidence).
- c2: Argument parsing and listing tests pass under `dotnet test`.
- c3: The capability installs from the app and THIRD_PARTY_NOTICES covers any redistributed binary.

### DM-657 (Sprint 3, null): Enforce reference corpus quarantine in Artis and supported game builds

## Context
The one guard the person chose: harvested data stays in a gitignored `reference_corpus/`, and nothing derived from it lands in shipped game content.

## In scope
- Manifest schema `reference_corpus/manifest.json`: one entry per file (path, SHA-256, source game, source asset path, extractor and version, date, derived-from chain for retargeted/cleaned outputs).
- A Node script shipped in the Skitarii extension `skills/artis-anim-harvest/scripts/corpus.mjs` with `init` (creates the folder, adds `reference_corpus/` to the repository's `.gitignore` once), `record <file> --from ...` and `check <projectRoot>` which hashes files under `Assets/` and `Content/` (and `SourceArt/`) and fails listing any whose hash matches a manifest entry.
- The `artis-blender-pipeline` export step and the engine import run `check` first and stop on failure.

## Source locations
`resources/skitarii/extension/skills/` (package from Sprint 2); `artis-blender-pipeline/SKILL.md`.

## Tests
- Vitest test for `corpus.mjs`: init is idempotent on `.gitignore`; check passes on a clean fixture and fails with the path when a corpus file is copied under `Assets/`; derived entries are matched too.


## Supported game-build enforcement
Use the same corpus checker before packaging in the supported Unity 6.3 and UE 5.8 game-build flows. Identify and record the exact supported editor/build commands and verified hook locations in the isolated Sprint 2 fixture projects before implementation; use the engine-supported pre-build integration where available and do not claim an unchecked path is protected. Do not add a second quarantine policy. Prove with actual engine build logs that clean fixtures build, contaminated fixtures fail before packaging with the path, and removal restores the clean build. Use manifest-listed disposable originals and derived files; no commercial corpus data is needed for these tests. Document build entry points and limits in DM-660.

Acceptance:
- c1: `corpus.mjs check` fails and names the file when a corpus-derived file is placed under Assets/ or Content/, and passes otherwise (test).
- c2: `init` adds the gitignore line once (test).
- c3: The Artis export and import steps run the check first.
- c4: On isolated Unity 6.3 and UE 5.8 fixtures, a clean supported game build succeeds. Copy a manifest-listed derived fixture into Assets/ or Content/ and rerun each supported build: it fails before packaging and names the offending path. Artis export and import likewise refuse the contaminated tree. Removing the file restores the clean build.

### DM-658 (Sprint 3, null): Write the animation harvest skill: format triage, extractors and REA-assisted parsers

## In scope
- `skills/artis-anim-harvest/SKILL.md` in the Skitarii extension: identify the engine/container (Unity `*_Data`, `.assets`, `.bundle`; Unreal `.pak`/`.utoc`; other), use the deterministic extractor first (AssetRipper for Unity; `ue-anim-extract` for Unreal), and fall back to REA only for proprietary packing: locate the loader or bone-transform buffer, write a small Python parser to standard `.bvh`/`.glb`, cache it in `reference_corpus/parsers/` with notes. Never disassemble float arrays when an extractor works.
- Every output recorded with `corpus.mjs record`; results then flow through `artis-rig-retarget` and `artis-anim-cleanup` onto the project's rig.
- States the person's purpose (reference learning from games they own) and that corpus content is never exported into the game.

## Source locations
`resources/skitarii/extension/skills/` and the Sprint 2 skills; `docs/decisions/0008-animation-harvest-toolchain.md`.

## Tests
- Extend the frontmatter test from Sprint 2 (new skill parsed, referenced scripts exist).


Acceptance:
- c1: Following the skill on the person's owned Unity and Unreal titles, Artis extracts one clip each into reference_corpus/ with manifest entries and retargets them onto a Rigify rig (evidence: manifest excerpt and turnaround render).
- c2: The frontmatter test covers the new skill.

### DM-659 (Sprint 3, null): Write the combat-timing extraction skill and its frame-data JSON schema

## In scope
- `skills/artis-combat-timing/schema/frame-data.schema.json`: per move: clip reference, fps, wind-up, active (hitbox) and recovery frame ranges, cancel and input-buffer windows, transitions (from/to state, crossfade duration, curve), layer masks (upper/lower body), foot-lock/planted intervals per foot; plus source provenance (manifest id).
- `skills/artis-combat-timing/SKILL.md`: use REA on the person's owned game to find state-machine and timing data (animation notifies, montage sections, state tables), record values with the evidence for each (address or asset path), write `reference_corpus/timing/<move>.json` valid against the schema, and how the project's controller consumes it (Unity and Unreal notes).
- A validator script `validate.mjs` the agent runs on each JSON file.

## Source locations
`resources/skitarii/extension/skills/` (Sprint 2 package).

## Tests
- Vitest test: the schema accepts a full example and rejects overlapping active/recovery ranges and negative frames; `validate.mjs` exit codes.


Acceptance:
- c1: The schema and validator accept a complete example and reject inconsistent frame windows (test).
- c2: On the person's owned game, Artis writes one validated timing file for a chosen attack with evidence per value (evidence).

### DM-660 (Sprint 3, null): Document animation harvesting, the corpus and its risks

## In scope
- `docs/runbooks/animation-harvest.md` (new): setup (REA, AssetRipper, ue-anim-extract), the triage flow, corpus layout and manifest, the quarantine check, combat-timing JSON, and a plain risk section: extraction usually conflicts with game EULAs, decrypting archives may count as circumvention in some jurisdictions, attaching debuggers to online or anti-cheat-protected games risks account bans; the person chose corpus quarantine as the only enforced guard (2026-11-15).
- Link from `docs/runbooks/skitarii-artis.md` and README.

## Tests
None: documentation only.


Document the checked Unity and Unreal game-build entry points and the clean/contaminated/restored quarantine demo using a disposable manifest-listed fixture. State which paths are not verified; do not claim they are protected.

Acceptance:
- c1: The runbook covers setup, flow, corpus, quarantine, timing JSON and the risk section.
- c2: It is linked from the Artis runbook and README.
- c3: The runbook lists the verified Unity and Unreal build entry points and provides a repeatable quarantine demo using a disposable fixture.


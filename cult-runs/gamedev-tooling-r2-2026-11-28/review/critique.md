# Critique of run-2 findings against the game dev epic (rev 3, DM-636..DM-660)

Acolyte Critic, 2026-11-28. Inputs: `../gamedev-tooling-2026-11-28/epic-digest.md` (saved plan), `findings/{engine-bridges,build-qa-playtest,content-audio-2d,animation-ai,assets-3d}.md`, `review/factcheck.md` (Steps 1 and 2).
I also spot-checked three primary sources myself. These checks are marked **[critic-verified]**:
- Windows-MCP README: https://raw.githubusercontent.com/CursorTouch/Windows-MCP/main/README.md
- `tripo-cli` npm readme and metadata: https://registry.npmjs.org/tripo-cli
- Blender Lab MCP readme and server source: https://projects.blender.org/lab/blender_mcp/raw/branch/main/readme.md and `addon/blender_mcp_addon/mcp_to_blender_server.py`

Other facts are cited from the findings and the fact check. I mark something `[INFERENCE]` when it is my own judgement.

Verdict key:
- **ADOPT**: into this epic now, with the conditions listed.
- **TRIAL**: only as a bounded probe in an investigation ticket (DM-645/DM-654), or as an optional ticket gated on that probe.
- **WATCH**: not now; a named revisit trigger.
- **REJECT**: no.

"Sibling" means the proposed sibling content epic. "QA epic" means the second sibling I propose below.

---

## 1. Verdict table (every researcher top pick)

### 1a. Engine bridges (`findings/engine-bridges.md` §1)

| # | Pick (researcher verdict) | Critic verdict | Ticket | Reason and conditions |
|---|---|---|---|---|
| EB1 | Unreal MCP `ModelContextProtocol` + `AllToolsets`, UE 5.8 (ADOPT) | **ADOPT, conditions** | DM-645 Q6, DM-649, DM-646 | Official and verified (factcheck S2 #1–3). Conditions:<br>(a) the confirmed `.uproject` edit enables both plugins;<br>(b) DM launches the editor with `-ModelContextProtocolStartServer -ModelContextProtocolPort=<per-project>` from a new managed "Open Unreal for agents" action, which DM-649 lacks today, and never touches Editor Preferences;<br>(c) never run `GenerateClientConfig`, because it writes `.mcp.json` plus a Codex TOML into the project root;<br>(d) `EnableAnalytics` defaults to true; DM-645 must find a non-repo way to turn it off (a launch-arg ini override `[INFERENCE]`), because writing `DefaultEngine.ini` is a repo write;<br>(e) the server has no auth and listens on loopback only, and `execute_tool_script` runs arbitrary Python, so disclose this in the runbook. |
| EB2 | Unity CLI 1.1.0 + `com.unity.pipeline` (ADOPT) | **ADOPT, conditions** | DM-645 Q7, DM-649, DM-647 | GA and verified. Conditions:<br>(a) the installer is **detect-only**, minimum 1.1.0 (Unity Hub installs the CLI); no `irm … \| iex`, no winget descriptor in this epic;<br>(b) `unity auth login` is a person-only credential step on the card. Whether the pipeline install needs it is only *partly verified* (factcheck S2 #6);<br>(c) `pipeline install` also writes a `unity-pipeline` skill into agent clients' skill folders. DM-645 must show whether this can be suppressed; if not, it goes to Decision D6;<br>(d) analytics opt-out env set by default;<br>(e) the agent surface is `unity command`/`eval` as primary, plus `unity mcp --tools <capture,run_tests>` only for capture;<br>(f) the "Pipeline 1.0" version is unverified, so pin it from the DM-645 record. |
| EB3a | Epic `unreal-engine-skills-for-claude-code-plugin`, skill only (TRIAL / "ADOPT-able") | **ADOPT, conditions** | Fold into DM-649 (Sprint 2), reusing the DM-639 sync script | MIT, vendor-written manual for the exact bridge adopted. Copy `skills/unreal-mcp/` only: no bash hook, no plugin manifest. **A reviewer must read its setup text** and strip or override anything that tells the agent to run `GenerateClientConfig` or edit preferences. It ships in Sprint 2, not Sprint 1: without DM-649's connection it teaches a tool the agent cannot reach. |
| EB3b | Unity `Unity-Technologies/skills` / `unity-agent-plugin` (TRIAL, licence check) | **WATCH** (do not vendor) | Decision D4 | Unity Companion License, not OSI; "for Unity-dependent projects", and DM ships to every user. The CLI's own `unity skill install` delivers them anyway, but writes outside DM's model (D6). Revisit if Unity relicenses or the person accepts the Companion License. |
| EB4 | awesome-gamedev-agent-skills v2.0.0 @ `2ee8518…` (ADOPT, no change) | **ADOPT, no change** | DM-639 | Confirmed by the fact check (row 1) and EB. Main is only docs ahead. |
| EB5 | Official connections for other engines: Roblox MCP, Godot CLI/LSP/DAP, Bevy BRP, Defold HTTP API, gm-cli MCP, PlayCanvas MCP (TRIAL; Roblox ADOPT) | **Split.** Godot, Bevy and Defold guidance text: **ADOPT into Sprint 1** (DM-640 guidance). Roblox, gm-cli and PlayCanvas capabilities: **WATCH**, for a follow-up epic | DM-640, DM-643 | Text-only hints need no installer and no Capabilities dependency, and they serve the "engine-agnostic" brief cheaply. The capability rows are new installs, new GPU-machine acceptance (Roblox account, GameMaker runtime download, PlayCanvas hosted editor at ~43k tokens of tools) and new ground for the person's "official only" rule. They have nothing to do with Artis or harvest, so they are scope bloat here (Decision D5). |
| EB6 | Detector additions: `*.yyp`, Babylon/PlayCanvas deps, UE source build, Godot `config/features`, connection hint (ADOPT) | **ADOPT, conditions** | DM-640, DM-643 | This is the Magos's "Sprint 1 absorbs detection" slot. Conditions:<br>- `.yyp`, the Babylon/PlayCanvas package names and the empty/GUID `EngineAssociation` are **secondhand or inference** (EB §4). Each needs a fixture test and a "low" or "source build" label.<br>- Where the router has no skills for an engine (GameMaker, PlayCanvas, Babylon), the guidance must say "detected; no pack skills" so it does not send the agent to a router that re-detects differently.<br>- The connection hint lists only connections that actually exist in this epic. |
| EB7 | Community live MCPs `hi-godot/godot-ai`, `bevy_brp_mcp` (TRIAL) | **WATCH** | none | `godot-ai` has telemetry on by default and its Configure step writes **global** client config or a checked-in `.mcp.json`. `bevy_brp_mcp` needs `cargo install` (no installer kind for it) and a code change in the game (`RemotePlugin`). Both are community projects, against the person's official-only stance. |
| EB8 | Third-party Unity MCPs (REJECT) | **REJECT** (agree) | Non-goals text | Fix the non-goal example: "openclaw" is unverified; name `CoplayDev/unity-mcp` and `IvanMurzak/Unity-MCP`. |
| EB9 | Phaser Game Agent MCP (REJECT) | **REJECT** (agree) | none | Paid cloud service, account needed. |
| EB10 | Babylon MCP servers, O3DE bindings/o3de-mcp, Coding-Solo/godot-mcp (WATCH) | **WATCH** (agree) | none | Narrow, low adoption, or idle. |

### 1b. Build / QA / playtest (`findings/build-qa-playtest.md` §1)

| # | Pick (researcher verdict) | Critic verdict | Ticket | Reason and conditions |
|---|---|---|---|---|
| BQ1 | Unity CLI `build`/`test`/`status`/`mcp` capture (ADOPT) | **ADOPT, narrowed** | DM-657 (build entry point), DM-645 Q7, new capture ticket | Use `unity build --target StandaloneWindows64 …` as the Unity build that DM-657 guards. Use `capture_game_view` as the Unity evidence path, **with the whole-desktop fallback disabled or the call refused** (BQA §2.4 privacy note). `unity test` reporting goes to the QA epic. |
| BQ2 | RunUAT BuildCookRun + Automation `-ReportExportPath` + Gauntlet (ADOPT) | **ADOPT for DM-657 only**; Gauntlet/Automation reporting → QA epic | DM-657 | BuildCookRun is the UE "supported build" DM-657 must hook. The pre-build hook types are still **unverified** (BQA §2.5), so DM-657 keeps its "identify and record" step. |
| BQ3 | Engine-agnostic run-and-capture harness (ADOPT as NEW-S3) | **ADOPT, narrowed into Sprint 2** | New ticket N-CAP (below) | DM-637 c5/c7 already require engine screenshots or captures that no ticket produces. Keep only what Sprint 2 needs: engine-native, **window-scoped** captures (Blender `look`, Unity `capture_game_view`, an Unreal MCP/console screenshot) saved as evidence. Packaged-build launch, input replay and video go to the QA epic. |
| BQ4 | Windows-MCP (TRIAL, fallback driver) | **REJECT for this epic**; WATCH for the QA epic | none | [critic-verified]:<br>- "All tools are enabled by default", including PowerShell, FileSystem and Registry.<br>- The relaxed/balanced/strict "policies" are desktop-ownership gating that "concerns desktop interference, not permissions or data safety". BQA's "access tiers" wording is wrong on this point.<br>- An unanswered consent countdown **starts AI control** of the person's mouse and keyboard.<br>- Telemetry goes to PostHog by default (`ANONYMIZED_TELEMETRY`).<br>- It reads user-global `~/.windows-mcp/config.toml` and needs Python 3.14+.<br>- `Screenshot` captures the desktop, which leaks other windows.<br>With `--tools Screenshot` only, it is a worse ffmpeg. |
| BQ5 | pixelmatch / odiff visual diff (TRIAL) | **WATCH** → QA epic | none | Visual regression is a QA deliverable, not Artis. pixelmatch (ISC, npm) is the right pick when that epic lands. |
| BQ6 | Godot headless export + gdUnit4/GUT (TRIAL) | **WATCH** → QA epic; the Godot CLI line goes into Sprint 1 guidance (EB5) | DM-640 text | Nothing in Sprints 2/3 builds Godot games. |
| BQ7 | Bevy `ci_testing` (TRIAL) | **WATCH** → QA epic | none | Needs a feature flag and a rebuild of the person's game. |
| BQ8 | Sentry SDKs + Sentry MCP (TRIAL, opt-in) | **REJECT for this epic**; WATCH for the QA epic | none | Cloud upload of crash dumps and screenshots (PII risk by Sentry's own warning). `sentry-mcp` is FSL-1.1 (source-available, non-compete). Edits project plugins. Needs an account. |
| BQ9 | Perf capture flags (UE `-trace`, Unity profiler log) (TRIAL) | **WATCH** → QA epic | none | No consumer in this epic. |
| BQ10 | RenderDoc (TRIAL) | **WATCH** | none | Injects into the game process; nothing in this epic reads GPU captures. |
| BQ11 | Tracy (WATCH) | **WATCH** (agree) | none | Requires instrumenting the game. |
| BQ12 | PIX pixtool (WATCH) | **WATCH** (agree) | none | D3D12/Windows only; terms not opened. |
| BQ13 | AltTester (WATCH) | **REJECT** for DM | none | GPL SDK inside the game build; the CLI needs a paid Desktop licence; Lite has a revenue cap and is GUI-only. |
| BQ14 | GameDriver (WATCH) | **WATCH** (agree) | none | Commercial, portal download; pricing secondhand. |
| BQ15 | GameCI (WATCH) | **WATCH** (agree) | none | Unity password as a repo secret; acceptance is local. |
| BQ16 | Airtest WATCH / Poco REJECT | agree | none | Superseded or stale. |
| BQ17 | Unity ML-Agents (REJECT) | **REJECT** (agree) | none | Training, not evidence. |
| BQ18 | Horde REJECT / BuildGraph WATCH | agree | none | Studio infrastructure. |
| BQ19 | VLM screenshot judging (TRIAL, advisory) | **ADOPT as wording only** | DM-650 / DM-653 | The epic already has `advisor: "@vision"` and reviewer image review. Add one sentence: VLM verdicts are advisory and never the gate. No new ticket. |
| BQ+ | ffmpeg gdigrab (§3.9 ADOPT) | **WATCH** → QA epic | none | Not needed once Sprint 2 capture is engine-native. Caveats: GDI may capture black frames on D3D12/Vulkan flip-model windows `[INFERENCE]`, and `ddagrab` is monitor-wide (leak). The build licence was unchecked. |
| BQ+ | UE Screenshot Comparison Tool (§3.3 TRIAL) | **WATCH** → QA epic | none | Ground-truth approval happens in a GUI. |

### 1c. Content / audio / 2D (`findings/content-audio-2d.md` §1a)

All content picks leave this epic, per the Magos. The verdicts below are for the **sibling epic outline**, except where a ticket number is given.

| # | Pick (researcher verdict) | Critic verdict | Lands | Reason and conditions |
|---|---|---|---|---|
| CT1 | Aseprite CLI + Lua, detect only (ADOPT) | **ADOPT (sibling)** | Sibling A | Needs a **detect-only** installer kind (EULA bars redistribution). Capabilities does not plan that kind today, so it is a cross-epic ask. |
| CT2 | Ink: inklecate + `inkjs-compiler` (ADOPT) | **ADOPT (sibling)** | Sibling A | MIT and npm-first, so it fits as-is. |
| CT3 | Yarn Spinner `ysc` 3.3.0 (ADOPT) | **ADOPT (sibling)**, re-verify the pin | Sibling A | Fact check S2 #18: the version came from the core repo; the YarnSpinner-Console release was **not opened**. Pin from the console repo. |
| CT4 | Tiled CLI + LDtk schema (ADOPT) | **ADOPT (sibling)** | Sibling A | The GPL covers the app only, run as a separate process. |
| CT5 | ACE-Step 1.5 (TRIAL) | **TRIAL (sibling C)**, base model only | Sibling C | Fact check S2 #17: "<4 GB" holds only for the base model; **XL needs ≥12 GB, ≥20 GB recommended**. "Trained on licensed music" is the vendor's claim. Allowlist the base model only. |
| CT6 | Kokoro-82M TTS (ADOPT, espeak-ng caveat) | **TRIAL (sibling C)** | Sibling C | espeak-ng is GPL-3.0-or-later and must never be copied into game content. Placeholder voice only. |
| CT7 | ElevenLabs SFX API + MCP (TRIAL, paid) | **TRIAL (sibling B)** | Sibling B | The free plan is non-commercial and needs attribution. Set `ELEVENLABS_MCP_BASE_PATH` (it defaults to the Desktop). The cap goes through the shared proxy. |
| CT8 | PixelLab / Retro Diffusion remote MCP (TRIAL) | **TRIAL (sibling B)** | Sibling B | These are remote HTTP MCPs, so the cap can **only** be enforced by an app-owned HTTP proxy. Pick one provider. |
| CT9 | jsfxr (ADOPT) | **ADOPT (sibling)** | Sibling A | Unlicense, npm, deterministic. |
| CT10 | ambientCG (ADOPT into DM-650) | **ADOPT into DM-650**, behind D2 | DM-650 | Duplicate of AS8; merge the two. CC0. It **widens** the confirmed "Poly Haven and Tripo" decision, so it goes to the person (D2). Whether its API has UA or attribution terms like Poly Haven's is **not checked**. |
| CT11 | ComfyUI + comfy-mcp (TRIAL) | **TRIAL (sibling C)**, one shared ComfyUI for 2D, audio and 3D | Sibling C | ComfyUI is GPL; comfy-mcp is AGPL-3.0-or-later or commercial. Separate process is fine. The real gate is a per-model licence allowlist. **Merge with AS7**, which proposes the same engine for 3D. |
| CT12 | Stable Audio Open 1.0 (TRIAL, conditional) | **WATCH** | none | US$1M revenue cap, registration, gated download. DM cannot attest revenue on the person's behalf. |
| CT13 | gettext + translate-toolkit; Crowdin CLI (ADOPT/TRIAL) | **ADOPT gettext/translate-toolkit (sibling A)**; Crowdin **WATCH** | Sibling A | Crowdin needs an account and project. |
| CT14 | Material Maker CLI (TRIAL) | **WATCH** | none | Agent-authored `.ptex` graphs are unproven. |
| CT15 | FMOD JS / Wwise WAAPI (WATCH) | **WATCH** (agree) | none | Proprietary, needs an account. |
| CT16 | UE PCG (WATCH) | **WATCH** (agree) | none | Reachable through Unreal MCP already. |
| CT-R | MusicGen/AudioGen, F5-TTS, XTTS-v2; EmberGen; TexturePacker (REJECT) | **REJECT** (agree) | Licence deny-list | Non-commercial weights; GUI-only; non-commercial free tier. |

### 1d. Animation (`findings/animation-ai.md` §1)

| # | Pick (researcher verdict) | Critic verdict | Ticket | Reason and conditions |
|---|---|---|---|---|
| AN1 | Foot-contact detection + foot-lock IK in `artis-anim-cleanup` (ADOPT) | **ADOPT** | DM-651 | Biggest fidelity gain per line of code. It is pure math, unit-testable on the Mac, and uses the Rigify leg IK the person already requires. Add the foot-slide metric to the mapping report. |
| AN2 | NVIDIA Kimodo (TRIAL, new optional ticket) | **TRIAL as a probe only** (DM-645 optional Q10); no implementation ticket in rev 4 | DM-645, Decision D8 | Blocking issues for an app capability:<br>- Linux-first; Windows "should work especially with Docker", but Docker is not an installer kind; it also builds a C++ extension.<br>- The text encoder is **gated Meta-Llama-3-8B-Instruct**: the person must accept Meta's licence and hand over a Hugging Face token. Llama 3 attribution/AUP obligations were not re-read.<br>- About 17 GB fully on GPU; the "<3 GB with CPU encoder" figure is **unverified** (fact check S2 #13); an 8B encoder on CPU is slow and RAM-heavy `[INFERENCE]`.<br>- The NVIDIA Open Model License can be updated unilaterally.<br>It is worth one 25-minute probe because it addresses the person's stated motivation. |
| AN3 | Rhubarb Lip Sync (ADOPT) | **WATCH here → sibling epic** (VO/narrative sprint) | Decision D7 | MIT, archive-friendly, last release 2025-04-03. But Artis's bases (Tripo, Rigify) carry **no viseme shape keys**; Rigify's face rig is bones. The test head would be a fixture with no production path. Lip-sync pairs naturally with sibling TTS/VO (Kokoro → Rhubarb). |
| AN4 | MetaHuman audio-driven animation (ADOPT, Unreal) | **WATCH** | Decision D7 | Unreal plus MetaHuman face rig only, outside Artis's Blender pipeline. MetaHuman terms not read. |
| AN5 | UE IK Retargeter Python batch (ADOPT) | **TRIAL as a skill note** | DM-650/DM-651 skill text, DM-658 | An optional in-engine retarget for UE-skeleton targets and UE-harvested clips, reached through the official connection. **Not** a second required pipeline: DM-651's bpy retarget stays the gate. |
| AN6 | GEM-X video→motion (TRIAL) | **WATCH** | none | The model card lists an A100 80 GB requirement; SOMA→BVH is undocumented; detector licences unverified. |
| AN7 | MetaHuman Markerless Mocap (TRIAL) | **WATCH** | none | Experimental; Fab terms and price only secondhand. |
| AN8 | DeepMotion Animate 3D API (TRIAL) | **REJECT for now** | none | Uploads the person's video to a third party; alpha API; pricing unverified. |
| AN9–14 | MotionBricks, ARDY, Audio2Face-3D, Cascadeur, Move API, FreeMoCap (WATCH) | **WATCH** (agree) | none | Reasons as the researcher gives them. ARDY also needs gated Llama. |
| AN-R | HY-Motion, FlowHMR, GVHMR, WHAM/4D-Humans (SMPL), MDM/MoMask, AMASS, LAFAN1 (REJECT) | **REJECT** (agree) | Deny-list | Non-commercial licences or territory exclusions. |
| AN-G | Licence deny-list as a guard (ADOPT) | **ADOPT, merged** into one licence policy with CT's weight allowlist and AS11 | DM-650 provenance, DM-653/DM-660 runbooks | One policy, not three: provenance fields `source`, `licence`, `weightsLicence`, `generator`, and a refusal rule. Add Mixamo: **verified** no-AI/ML terms (fact check S2 #16). The researcher's "Mixamo unverified" is now resolved. |

### 1e. Assets 3D (`findings/assets-3d.md` §1)

| # | Pick (researcher verdict) | Critic verdict | Ticket | Reason and conditions |
|---|---|---|---|---|
| AS1 | `tripo-cli` (npm) with `tripo mcp`, replacing `tripo-mcp` (ADOPT) | **ADOPT, conditions** | DM-648, DM-645 Q5 | `tripo-mcp` has been idle since 2025-04 and depends on a GUI-installed add-on (fact check S1 #6). `tripo-cli` 0.11.4 is MIT [critic-verified]. Conditions:<br>(a) **`engines.node >=22.12.0`** [critic-verified]; the npm installer must provide that Node version. Confirm what Node the Capabilities runner uses (Electron's bundled Node or its own).<br>(b) Plain `tripo mcp` exposes **5 tools**, `--toolset full` exposes **26** [critic-verified]. Start with 5 unless DM-645 shows rig/retopo needs the full set.<br>(c) The cap proxy is **default-deny**: forward only allowlisted read-only tools freely; every other or unknown tool counts against the cap.<br>(d) "Image/model inputs also accept local file paths" [critic-verified]. The proxy must confine path arguments to `ArtStaging/`, or the agent can upload any local file to Tripo.<br>(e) `TRIPO_ANALYTICS_ENABLED=0` (on by default; it sends the calling agent and the account id [critic-verified]); `TRIPO_HOME` per chat.<br>(f) Disclose cost: P2 is 100–130 credits per generation [critic-verified], about US$1–1.30 at 1 credit = $0.01. |
| AS2 | mcp-for-blender, re-pin 2.3.4, harden (ADOPT) | **ADOPT, conditions** | DM-645 Q2, DM-647, DM-650 | Conditions:<br>- `DISABLE_TELEMETRY=true` (opt-out telemetry, which the README says "may be used … to train AI models").<br>- **Never** pass `BLENDERMCP_*_API_KEY`; generator toggles off (the Tripo key here bypasses the DM-648 cap).<br>- Poly Haven only, with its UA and attribution duties (fact check S1 #16). Whether the addon sends a unique UA is unverified.<br>- `BLENDERMCP_ADDONS_DIR` points to the app-owned Blender config.<br>- Fallback `py -m blender_mcp` when Smart App Control blocks the unsigned exe.<br>- 2.3.4 was uploaded **today**: record it as the candidate and pin at DM-645 time.<br>- Use the `look` tool as the named self-check primitive. |
| AS3 | Asset gate: glTF-Validator + glTF Transform + gltfpack (ADOPT, new ticket) | **ADOPT, trimmed** (validate + inspect + budget report; drop LOD generation) | New Sprint 2 ticket N-GATE, or DM-650 sub-scope | Engines import **FBX**, but the gate validates the **GLB twin**, which is a proxy check. Say so in the acceptance text. gltfpack LODs come out as GLB and do not reach the FBX import, so drop LOD generation: Unreal uses Nanite, and Unity LOD tooling is unverified. The validator is a `2.0.0-dev` archive; Khronos also publishes an npm build `[INFERENCE, check]`, which would avoid the archive kind. |
| AS4 | Tripo hosted post-processing: P2 quads, Retopo v3, Smart UV, Rigging v3 with `spec`/`rig_type` (ADOPT inside DM-648/650) | **ADOPT as skill guidance**; hosted rigging as a D3 option | DM-650, DM-648, Decision D3 | It makes "Tripo base" game-ready. Every call spends credits, so all of it sits under the same cap. The skill must request rig `model=v3.0-…` explicitly (the default is still v1.0). Engine-native `spec=unity/unreal` skeletons stay optional; **Rigify required stands**. |
| AS5 | Blender Lab official MCP (TRIAL) | **TRIAL as a DM-645 Q2 comparison only**; ship **one** Blender MCP | DM-645 Q2 | GPL-3.0-or-later as a separate process is fine. Problems:<br>- **No PyPI release**: it installs from git (`mcp/blmcp`), which needs a uv **git source** the descriptor does not plan.<br>- Its entry point is also named **`blender-mcp`** [critic-verified], which collides in a shared uv tool bin dir with the legacy mcp-for-blender entry.<br>- It uses port 9876, which is **configurable in addon preferences** [critic-verified]. The `BLENDER_MCP_PORT` env var is unverified.<br>Its value is the headless `*_for_cli` tools and offline bpy docs. Switching from mcp-for-blender would reverse a confirmed decision (D10). |
| AS6 | SkinTokens for DM-652; UniRig → WATCH (TRIAL) | **TRIAL in DM-645 Q8, chosen by VRAM** | DM-652, DM-645 Q8, D3 | SkinTokens needs **≥14 GB**: it fails a 12 GB card and fits 16 GB. UniRig needs ≥8 GB, but its full checkpoints are still "planned". Both have flash-attn/spconv-class builds, so WSL2 is the realistic route (`[INFERENCE]`, undocumented). The probe records `nvidia-smi` VRAM and picks one. |
| AS7 | ComfyUI TRELLIS.2 / Pixal3D local generation (TRIAL, new optional ticket) | **WATCH here**; one ComfyUI in sibling C | Sibling C | The reference repo is Linux-only and needs **≥24 GB**; int8 VRAM on 12–16 GB is unverified. DINOv3 and Pixal3D licences were not checked. It adds a second managed server to Sprint 2 for an optional feature. |
| AS8 | CC0 libraries: Poly Haven + Kenney + ambientCG + Quaternius (ADOPT) | **ADOPT behind D2** (sourcing text + provenance licence field) | DM-650 | Kenney and Quaternius are **downloads only, no API**: the person drops files into the folder and the agent does not fetch them. Quaternius is "CC0 **or QAL** per kit", so record the kit's licence. Merge with CT10. |
| AS9 | Meshy API (WATCH) | **WATCH** (agree) | none | Paid plan required; the generic DM-648 descriptor keeps the door open. |
| AS10 | StableGen (WATCH) | **WATCH** (agree) | none | GPL, GUI-centric. |
| AS11 | Hunyuan3D 2.1 / Part (REJECT for shipped assets) | **REJECT** (agree), deny-list | Licence policy | EU/UK/South Korea excluded and the licence reaches **Output** (fact check S2 #15). If the person lives in those regions, it is unusable even for reference. |
| AS12 | Stable Fast 3D / SPAR3D (REJECT) | **REJECT** (agree) | none | Revenue cap; stale. |
| AS13 | Instant Meshes / QuadRemesher / Simplygon (WATCH/REJECT) | agree | none | Blender built-ins and Tripo retopo cover this. |

---

## 2. Prioritized epic changes

### MUST (correctness, safety or confirmed-decision fidelity)

1. **DM-649 Unreal setup** (EB1):
   - enable `ModelContextProtocol` **and** `AllToolsets`;
   - add an "Open Unreal for agents" managed-process action with `-ModelContextProtocolStartServer -ModelContextProtocolPort=<allocated>`;
   - never run `GenerateClientConfig`;
   - analytics off without repo writes (DM-645 Q6 probes the mechanism);
   - note that UE 5.9 auto-starts the server, so DM-649 must cope with an already-running server on port 8000.
2. **DM-646 `mcpServer` spec becomes a union**: `{transport:"stdio", command, args, env}` or `{transport:"http", url, headers}`, with env and header values resolved from the secret store. Port allocation per project and per editor instance. Unreal MCP is local HTTP, and the sibling's remote MCPs need the same field. Without this, DM-649 cannot be built as written.
3. **DM-648 rewritten for `tripo-cli`** (npm source, not uv). The cap is enforced by an **app-owned stdio MCP proxy** (remove "pass remaining budget in the overlay": no server honours it). The proxy is default-deny for unknown tools and confines path arguments to `ArtStaging/`. Telemetry off, `TRIPO_HOME` per chat, Node ≥22.12. Name the descriptor generically ("paid generation API capability") so the sibling reuses it.
4. **DM-647 / DM-650 mcp-for-blender hardening** (AS2), and **close the cap bypass**: no generator keys passed to the addon. Blender pin moves from "4.5 LTS / 5.x" to **5.2.x** (5.2.5 verified; "5.2 is LTS" unverified, so DM-645 confirms).
5. **DM-649 Unity setup** (EB2): detect-only CLI ≥1.1.0, the person-only `unity auth login` step, analytics opt-out, control the side effect where `pipeline install` writes skills into client folders, choose the surface (CLI primary, `unity mcp --tools` for capture).
6. **Widen the "no writes" non-goal and enforce it.** Today it covers only "the person's repository". Third-party setup commands also write to the repo or to user-global config:
   - Unreal `GenerateClientConfig`: `.mcp.json` and Codex TOML;
   - Unity `pipeline install`: client skill folders;
   - `godot-ai` Configure: global client config;
   - Windows-MCP: `~/.windows-mcp`;
   - `tripo-cli`: `~/.tripo`;
   - mcp-for-blender: addon into the person's Blender.

   Add: "Capability setup writes only to the app-owned capability folder, the per-chat overlay, and the confirmed project-file edits." Back it with a test (TC-W below).
7. **Evidence capture ticket N-CAP in Sprint 2** (BQ3, narrowed). DM-637 c5/c7 already require engine captures. Capture must be window-scoped and engine-native, and **any desktop-wide fallback is disabled**: Unity `capture_game_view` falls back to "an OS-level screenshot of the entire desktop". Evidence images can leave the machine through `add_attachment` and the PR, so a leak would publish the person's screen.
8. **Telemetry policy across all capability descriptors.** Opt-out env or setting by default, and disclosure text lists what each tool sends. The tools and their defaults:

   | Tool | Telemetry default |
   |---|---|
   | Unreal MCP | `EnableAnalytics` true |
   | Unity CLI | first-install event plus analytics |
   | mcp-for-blender | on, opt-out |
   | `tripo-cli` | on |
   | Windows-MCP | PostHog |
   | `godot-ai` | on |
9. **Poly Haven obligations** (fact check S1 #16): a unique User-Agent and a visible "assets from Poly Haven" attribution, in DM-647/650 and the card.
10. **DM-640 detection additions** (EB6), with low-confidence labels and fixture tests. Add Godot and Bevy/Defold "official surface" lines to `gamedevGuidance` (EB5, text only). This is the Magos's "Sprint 1 absorbs detection" slot.
11. **Stale text fixes**:
    - "Unity CLI is new" → GA 1.1.0 (2026-11-25);
    - UniRig "over 8 GB" → "at least 8 GB";
    - AssetRipper "headless" = a local web/MCP server, not a batch CLI (fact check S1 #12), so DM-655 and DM-658 drive its HTTP/MCP API;
    - non-goal "openclaw" → the real repo names;
    - the evidence line on Unity MCP: MCP remains available through `unity mcp`.
12. **DM-657 names the build entry points**: `unity build --target StandaloneWindows64 …` and `RunUAT BuildCookRun … -build -cook -pak -stage`. The pre-build hook locations stay a recorded probe (unverified).

### SHOULD

1. **DM-651 adds foot contact and foot lock** (AN1, tests T1–T3 from animation-ai §1.1).
2. **N-GATE asset gate** (AS3, trimmed): validator + inspect + budget report, recorded in provenance, with the FBX-vs-GLB limitation stated.
3. **Epic `unreal-mcp` skill vendored in Sprint 2** with DM-649 (EB3a), reusing the DM-639 sync script with a second pinned source. Not Unity's skills (D4).
4. **One licence policy** (AN-G + CT 1b + AS11) in provenance (`licence`, `weightsLicence`, `generator`) plus a deny-list in the DM-653/DM-660 runbooks, including Mixamo's no-AI/ML terms and the Hunyuan territory clause.
5. **DM-645 Q8 chooses the learned rigger by VRAM** (AS6). DM-652's text names SkinTokens/UniRig/Tripo hosted as options (D3).
6. **s4 / DM-637 wording**: "prop from Poly Haven, character from Tripo (or a CC0 kit the person supplies)". Poly Haven has no rig-ready characters (assets-3d §2.1, `[INFERENCE]` but plausible).
7. **DM-645 Q9 lists the installer kinds this epic actually needs** and flags any the Capabilities epic lacks: npm, archive, uv (PyPI), **detect-only** (Unity CLI, engines, Blender existing install), WSL2 env (DM-652).

   It also records the kinds rejected for this epic:
   - winget/MSIX;
   - `irm | iex` scripts;
   - Docker;
   - uv-from-git (only if AS5 wins).

### COULD

1. DM-645 optional Q10: a 25-minute Kimodo probe (AN2) that records install route, VRAM with the CPU encoder, and HF/Llama gating.
2. DM-645 Q2: a Blender Lab MCP side-by-side (AS5) that records the port plan and the entry-point collision.
3. A skill note on the UE IK Retargeter Python path for Unreal targets and UE-harvested clips (AN5).
4. Outcome wording: "arms every agent for game work" → "for game code and 3D/animation work; content tools: see sibling epic" (content-audio-2d §2a.3).

### Proposed test cases for the new or changed items the researchers left untested

| ID | startingCondition | action | expectedResult | verificationMethod |
|---|---|---|---|---|
| TC-W (non-goal guard) | Fixture repo plus fake HOME. Unreal, Unity and Tripo capabilities enabled with stubbed tool binaries that record file writes. | Run each capability's setup and launch-overlay build. | No file is created or changed outside the capability folder, the per-chat dir and the confirmed `.uproject`/`manifest.json` edit. No `.mcp.json` and no files under `HOME/.claude`, `.codex`, `.tripo` or `.windows-mcp`. | Unit test that snapshots both trees before and after. |
| TC-H (`mcpServer` union) | Two descriptors: stdio (`tripo mcp`) and http (`http://127.0.0.1:8123/mcp`, header from the secret store). | Build the OMP overlay for a game-folder chat. | Overlay has both entries in OMP's schema. The header value is resolved but not present in any tracked file. The non-game folder gets no overlay. | Overlay-writer unit test plus a grep of written files for the secret. |
| TC-C (capture is window-scoped) | Unity capture backend stubbed to report "main thread unresponsive". | The N-CAP capture call. | Capture fails with a readable error. No desktop-wide image is written or attached. | Unit test on the capture wrapper; a GPU-machine run attaches the real window capture. |
| TC-P (Tripo proxy) | Cap = 1. A stub `tripo mcp` lists 5 tools plus one unknown tool. | Call an unknown tool, then a billable tool, then a tool with an `image` path outside `ArtStaging/`. | Unknown tool counts against the cap, so the billable call is refused. The out-of-staging path is refused before forwarding. | Proxy unit test. |
| TC-T (telemetry off) | Each registered descriptor. | Build its launch env and argv. | Opt-out set for every tool that has one: `DISABLE_TELEMETRY`, `TRIPO_ANALYTICS_ENABLED=0`, the Unity opt-out env, Unreal analytics arg. The disclosure text lists telemetry. | Descriptor unit test. |

---

## 3. Contradictions between findings (and with the epic)

1. **Unity CLI version.** Fact check Step 1 implied 1.0.1. EB, BQA and fact check Step 2 say **1.1.0 (2026-11-25)**. Resolved: 1.1.0.

   The pinning style still conflicts:
   - BQA: range `>=1.1.0 <2`;
   - Capabilities: exact pins;
   - my verdict: detect-only.

   Resolution: detect-only with **minimum** 1.1.0, and record the observed version in evidence. "Pipeline 1.0" is only partly verified.
2. **`tripo-mcp` vs `tripo-cli`.** Fact check S1 says "pin is fine, gate on investigation". Assets3D says replace it. The evidence favours `tripo-cli`: an active vendor CLI against an alpha idle since 2025-04. This also moves Tripo from the uv kind to the npm kind, so the uv kind is now needed only for mcp-for-blender (and Windows-MCP, which I reject).
3. **Learned rigging: UniRig vs SkinTokens vs Tripo hosted rigging.**
   - DM-652 (epic) uses UniRig through WSL2.
   - Assets3D: SkinTokens, with UniRig on WATCH.
   - Assets3D §1.4: Tripo hosted `rig_type` needs no WSL2.

   These options are not interchangeable:
   - SkinTokens needs ≥14 GB and excludes a 12 GB card;
   - UniRig's full checkpoints are unreleased;
   - Tripo spends credits and emits non-Rigify skeletons.

   Resolution: DM-645 Q8 measures, and the person chooses (D3). Rigify stays required.
4. **Blender MCP port and name clash.** mcp-for-blender and Blender Lab MCP both default to **9876**, and both expose a `blender-mcp` command [critic-verified for Lab]. Running both breaks silently: the first listener wins. Resolution: one Blender MCP per install. Lab's port is configurable in addon preferences, so if both are ever needed, the app-owned config sets distinct ports.
5. **Game QA sprint placed before Artis vs the Capabilities dependency.** BQA wants it before Artis, but its own entry criteria need Capabilities for Windows-MCP and ffmpeg, the same gate Sprint 2 has. Placing it first unblocks nothing earlier unless it is limited to detect-only engine tools. It also renumbers a sprint order the person confirmed ("one epic, three sprints"). Resolution: §4a.
6. **Which Unity surface Artis uses.** EB: `unity command`/`eval` are "faster and use fewer tokens". BQA: `unity mcp` capture tools. Both are right for different jobs. Resolution: CLI for actions, `unity mcp --tools` allowlist for capture only.
7. **Unreal capture is unproven.** BQA says Unreal MCP screenshot tools are "not verified, see Engine Bridges". EB never verifies them either. DM-637 c5/c7 still require Unreal captures. Resolution: DM-645 Q6 must name the capture tool or console command (`HighResShot` `[INFERENCE]`) before N-CAP is dispatched.
8. **ComfyUI appears twice**: Content N4 (2D/audio) and Assets3D AS7 (3D). Resolution: one ComfyUI capability in sibling C with a per-model allowlist.
9. **ambientCG appears twice** (CT10, AS8). Resolution: one DM-650 change behind D2.
10. **Three licence mechanisms**: Animation's deny-list, Content's weight allowlist and Assets3D's provenance refusal. Resolution: one policy (SHOULD 4).
11. **Mixamo.** Animation says terms are `unverified`; Assets3D and fact check S2 #16 **verified** the no-AI/ML clause. Resolution: verified; it does not affect retarget use, and it blocks any future training.
12. **Remote vs local HTTP MCP.** EB needs local HTTP (Unreal); Content needs remote HTTP with headers. Both are answered by the one union in MUST 2. Content's claim that remote caps require a proxy is correct, and it applies to Tripo as well (MUST 3).
13. **Kimodo VRAM.** Animation states "<3 GB with CPU encoder" as fact; the fact check marks it unverified. ACE-Step "<4 GB" holds only for the base model. Both researchers overstated low-VRAM fit.
14. **UE 5.9.** EB says the server is "enabled by default"; BQA says "toolsets off by default (UE-412135)". These are consistent: the server is on but has no tools without `AllToolsets`. Keep 5.8. DM-649's `AllToolsets` edit stays necessary under 5.9.

---

## 4. Structural proposals

### 4a. New Game QA sprint (BQA NEW-S)
- **Is it a deliverable?** Yes. "Ask any agent to build and smoke-test the game and get pass/fail plus real screenshots/video" can be checked by a person.
- **Does it belong in this epic?** No:
  - it builds on Sprint 1 only, not on Artis or harvest, so it fails the "subsequent sprints build off the past sprints" test as a Sprint 4;
  - as a new Sprint 2 it reorders the confirmed plan;
  - its scope is 5 tickets across 4 engines;
  - its leading driver (Windows-MCP) is a security liability (BQ4).
- **Capabilities dependency.** Yes for any install. Without installs it could run engine-bundled tools on detect-only, but then it still needs a detect-only kind.
- **Recommendation.** Make it a sibling **"Game QA: build, test and capture"** epic, with these entry criteria:
  - this epic's Sprint 1 is approved;
  - Capabilities is complete;
  - the GPU machine is available.

  Pull only two pieces into this epic: N-CAP (Sprint 2) and the DM-657 build entry points (Sprint 3). Decision D1.

### 4b. New tickets proposed by the researchers

| Proposal | Verdict | Where |
|---|---|---|
| Engine-vendor skills (EB "ticket A") | ADOPT the Epic part; WATCH the Unity part | Fold into DM-649 / Sprint 2; Unity → D4 |
| Other-engine connections (EB "ticket B") | Guidance text: ADOPT (Sprint 1). Capabilities: WATCH | DM-640; follow-up epic (D5) |
| Unreal MCP correction tests (EB "ticket C") | ADOPT | Fold into DM-649 tests |
| Asset gate (AS 1.3) | ADOPT, trimmed | N-GATE, Sprint 2 |
| Local generation via ComfyUI (AS 1.7) | WATCH here | Sibling C |
| Kimodo (AN ticket A) | Probe only | DM-645 Q10 (D8) |
| Lip-sync / facial (AN ticket B) | Move out | Sibling epic VO sprint (D7) |
| Video-to-motion spike (AN ticket C) | REJECT for rev 4 | A spike with no deliverable; every candidate is WATCH or REJECT |
| Capture harness (BQA NEW-S3) | ADOPT, narrowed | N-CAP, Sprint 2 |
| QA sprint (BQA NEW-S) | Move out | QA sibling epic (D1) |

### 4c. Sibling content epic (Content §1c)
ADOPT as an **outline only**, with a tighter first sprint:
- **Sprint A (deterministic CLIs and skills, any machine)** is the deliverable: CT1–CT4, CT9, CT13.
- **Sprints B (paid APIs) and C (GPU local generators, one ComfyUI)** follow only if A is accepted.
- Lip-sync (AN3) joins the VO work in C.

Cross-epic asks of Capabilities: a **detect-only** kind (Aseprite), the `mcpServer` HTTP union, and the cap proxy (HTTP flavour for remote MCPs). The sibling must reuse this epic's DM-646/DM-648 mechanisms, not invent new ones.

---

## 5. Weak spots in the epic that the findings expose

1. **Repo and user-global writes beyond the non-goal.** See MUST 6. The worst offenders are Unreal `GenerateClientConfig` (repo root) and Unity `pipeline install`, which writes skills into every agent client's skill folder. The second directly undercuts the confirmed decision "skills are delivered by the app, nothing written to deliver them".
2. **`mcpServer` is stdio-only.** It cannot express Unreal MCP (HTTP-only, loopback, per-port) or any remote MCP. DM-649 is unbuildable as written (MUST 2).
3. **The per-chat cap is unenforceable as specified.** DM-648 offers "overlay passes remaining budget" or a proxy, and no server honours a budget field. Two bypasses exist: mcp-for-blender's own `generate_3d` with a Tripo key, and `tripo-cli`'s 26-tool full set where rig, retopo and UV calls are billable too. Only a default-deny proxy works (MUST 3).
4. **Screenshot evidence can leak the desktop.**
   - Unity's capture fallback is whole-desktop.
   - Windows-MCP `Screenshot` and ffmpeg `ddagrab` are desktop or monitor scope.
   - Sprint 2 and 3 checkpoints attach images that are reviewed and may be pushed.

   No ticket says "window-scoped only" (MUST 7, TC-C).
5. **Unauthenticated localhost control planes**: Unreal MCP on 8000 (arbitrary Python via `execute_tool_script`), the Blender socket on 9876 (bpy exec), the Unity Pipeline HTTP API (port 7800 seen in a docs screenshot). Any local process can drive them. That is acceptable on the person's single-user machine, but the runbook should say so, and DM should start them only on demand and stop them with the managed process.
6. **The installer convention does not cover what is adopted.**

   | Tool | Install route |
   |---|---|
   | Unity CLI | detect-only, or winget/script |
   | Aseprite | detect-only |
   | UniRig/SkinTokens | WSL2 environment |
   | Kimodo | Docker |
   | Blender Lab MCP | uv-from-git |
   | `tripo-cli` | npm, but needs Node ≥22.12 |

   DM-645 Q9 must state which kinds Capabilities really ships, before Sprint 2 dispatch (SHOULD 7).
7. **Acceptance depends on undefined capture**: DM-637 c5/c7 Unreal and Unity captures; Unreal's tool is unverified (contradiction 7).
8. **Telemetry by default in at least five adopted tools**, with no policy (MUST 8).
9. **Sourcing realism**: "Poly Haven or Tripo base" for a character effectively means Tripo, so Sprint 2 acceptance spends credits. Disclose that, or allow a person-supplied CC0 kit (SHOULD 6, D2).
10. **Fresh pins**: mcp-for-blender 2.3.4 was published today and Unity CLI 1.1.0 three days ago. DM-645 should pin what it actually ran, not this file's numbers.

---

## 6. Decisions for the person (reversals or extensions of confirmed decisions; the Magos raises them)

| ID | Confirmed decision touched | Options | Recommendation |
|---|---|---|---|
| D1 | "One epic, three sprints" | (a) Game QA as a sibling epic; (b) Sprint 4 here; (c) new Sprint 2 before Artis (BQA) | **(a).** Keep only N-CAP and the DM-657 build entry points here. |
| D2 | "Asset sources: Poly Haven and Tripo" | (a) add ambientCG (API, CC0); (b) also Kenney/Quaternius as person-supplied downloads; (c) unchanged | **(a)+(b).** Zero cost and no key; record each Quaternius kit's licence (CC0 or QAL). |
| D3 | "UniRig optional through WSL2" | (a) keep UniRig; (b) SkinTokens (≥14 GB); (c) Tripo hosted rigging for non-humanoids (credits, no WSL2); (d) drop DM-652 | **Probe, then (c) as the default optional route**, with (a)/(b) only if VRAM and WSL2 pass. Rigify stays required in all cases. |
| D4 | "Pack source: vendored pinned release" (extension to vendor skills) | (a) vendor Epic MIT `unreal-mcp` skill only; (b) also Unity skills under the Companion License; (c) neither | **(a).** |
| D5 | "Engine connections: official only, Unreal MCP + Unity CLI" | (a) extend "official" to other engines' own CLI/HTTP/MCP surfaces in a follow-up epic; (b) text hints only; (c) unchanged | **(b) now, (a) later.** |
| D6 | "Nothing written to deliver skills" | If `unity pipeline install` cannot skip its skill install: (a) accept with disclosure and `unity skill uninstall` on Revert; (b) run setup with an isolated HOME/profile `[INFERENCE: may break auth]`; (c) skip the Pipeline and use the CLI batch-only (loses `unity command`) | **(a)**, only after DM-645 shows exactly which folders are written. |
| D7 | Artis scope (body animation) | (a) lip-sync/facial in the sibling's VO sprint; (b) a new ticket here | **(a).** |
| D8 | "Training motion models on the corpus" is a non-goal (Kimodo is generation, not training) | (a) DM-645 probe only; (b) an optional ticket gated on the probe; (c) none | **(a)**, then (b) in a later revision if GO. The person must also accept Meta's Llama 3 licence and supply an HF token. |
| D9 | Consent model for capabilities | Telemetry opt-out by default for every tool vs leaving vendor defaults | **Opt-out by default**, with the disclosure stating it. |
| D10 | "Artis is MCP first with mcp-for-blender" | Switch to the Blender Lab MCP if the DM-645 comparison favours it | **Keep mcp-for-blender** unless it fails DM-645. Ship one Blender MCP only. |

---

## 7. Disagreements with researchers

- **Build QA:**
  - Windows-MCP is not a safe "fallback driver". Its tiers gate desktop interference, not permissions; PowerShell, FileSystem and Registry are on by default; and an unanswered consent prompt hands the person's desktop to the agent [critic-verified]. The file's "Access tiers" row is misleading.
  - Putting a QA sprint before Artis contradicts BQA's own Capabilities entry criterion, and it reorders a confirmed plan.
  - Sentry as an opt-in for local playtests sends crash data to the cloud for little evidence value here.
- **Engine Bridges:**
  - The Epic skill belongs in Sprint 2 with DM-649, not Sprint 1, and its setup text must be reviewed for repo-writing instructions.
  - The other-engine **capabilities** (Roblox, gm-cli, PlayCanvas) are scope bloat for this epic; text hints are enough now.
  - Several detector signals are secondhand and need fixtures, not ADOPT on faith.
- **Assets 3D:**
  - The asset gate validates a GLB twin while engines import FBX, and its LODs never reach the engine; trim it.
  - `--toolset full` (26 tools) widens the billable surface. Start with the 5-tool default and a default-deny proxy.
  - Blender Lab MCP as "TRIAL" understates the install cost: no PyPI, a uv git source, and a `blender-mcp` name collision.
  - ComfyUI local 3D at ≥24 GB (reference) does not fit 12–16 GB.
- **Animation:**
  - Kimodo is a probe, not an app capability yet: Docker, a C++ build, gated Llama and an unverified low-VRAM claim.
  - Rhubarb is ADOPT-worthy as a tool, but has no target in Artis's pipeline (no viseme shape keys on Tripo/Rigify bases), so it belongs with the sibling's VO work.
  - The video-to-motion spike has no viable candidate on 12–16 GB that is not cloud.
- **Content:**
  - Agree on the sibling placement.
  - ACE-Step's "<4 GB" is base-model only, so allowlist the base model.
  - Yarn `ysc` 3.3.0 must be re-pinned from the console repo.
  - Stable Audio Open stays WATCH: DM cannot attest the person's revenue.
- **Fact check:** no disagreement. Its Step 2 self-correction (Unity CLI 1.1.0) resolves the one cross-file conflict it created. `build-qa-playtest.md` was not fact-checked (S2 #22), so BQA claims used here, notably the Unity capture fallback and the build commands, are researcher-verified only.

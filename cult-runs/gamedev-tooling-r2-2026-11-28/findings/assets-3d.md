# Assets 3D: generation, retopo/LOD, texturing, rigging, Blender agent surfaces, libraries, validation

Acolyte Assets 3D (slot 4), run 2, 2026-11-28. Scope: tools people use to make game-ready models and assets, judged for Dark Mechanicus (DM)
agent drivability and vetted against epic `ep_01m7h1qbqx5r4c5dr6np335310` Sprint 2 (DM-645/647/648/650/652).

Evidence rule used here: `verified` = I opened the primary source in this session (URL given). `secondhand` = I read it in a third-party
page (named). `[INFERENCE]` = my reasoning, not a fact on a page. Prior-run files were used only as leads; several of their claims are
wrong (listed in section 2.3).

---

## 1. Top picks (ranked)

| # | Tool | Verdict | Epic ticket it changes |
|---|---|---|---|
| 1 | **Tripo CLI** (`tripo-cli`, npm, with `tripo mcp`) replacing `tripo-mcp` | **ADOPT** | DM-648, DM-645 Q5, DM-650 (sourcing), s5/c4 |
| 2 | **mcp-for-blender 2.3.4** with telemetry off and generators off | **ADOPT (keep, re-pin, harden)** | DM-645 Q2, DM-647, DM-650 |
| 3 | **Asset gate: glTF-Validator + glTF Transform CLI + gltfpack/meshoptimizer** | **ADOPT (NEW ticket)** | NEW DM-6xx "asset gate"; DM-650 export invariants |
| 4 | **Tripo hosted post-processing** (P2 quad model, Retopology v3.0 + Smart UV, Rigging v3.0 with `unity`/`unreal`/`mixamo` specs, non-humanoid rig types) | **ADOPT inside DM-648/650** | DM-648, DM-650, DM-652 (hosted alternative to WSL2) |
| 5 | **Blender Lab official MCP** (`mcp` extension, GPL-3.0-or-later, Blender ≥ 5.1) | **TRIAL** | DM-645 Q2 (evaluate alongside), DM-647 (port plan) |
| 6 | **SkinTokens / TokenRig** (UniRig successor, MIT) | **TRIAL (as DM-652's model)**; UniRig → WATCH | DM-652, DM-645 Q8 |
| 7 | **ComfyUI native TRELLIS.2 / Pixal3D** (key-free local generation) | **TRIAL (NEW optional ticket)** | NEW DM-6xx "local generation" |
| 8 | **CC0 libraries: Poly Haven (keep) + Kenney + ambientCG + Quaternius (CC0/QAL)** | **ADOPT** (sourcing + provenance licence field) | DM-650 `artis-asset-sourcing`, provenance.json |
| 9 | **Meshy API** (rigging with `blender_rigify_basic_human` / `ue5_mannequin` / `unity_humanoid` templates) | **WATCH** (second provider; paid plan required) | none now; DM-648 could generalise to "provider" later |
| 10 | **StableGen** (Blender add-on → ComfyUI; TRELLIS.2 + SkinTokens + Marigold PBR bake) | **WATCH** (GPL-3.0, GUI-centric) | none |
| 11 | **Hunyuan3D 2.1 / Hunyuan3D-Part local weights** | **REJECT for shipped assets** | DM-650 provenance must refuse; risk note |
| 12 | **Stable Fast 3D / SPAR3D** | **REJECT** (Stability Community Licence revenue cap; stale) | none |
| 13 | **Instant Meshes / QuadRemesher / Simplygon** | **WATCH / REJECT** (dormant, paid GUI add-on, license-key SDK) | none; Blender built-ins + Tripo retopo cover it |

### 1.1 Tripo CLI replaces tripo-mcp (ADOPT) → DM-648, DM-645 Q5

Why: the epic's `tripo-mcp` is an alpha, Blender-addon-dependent toy (PyPI `tripo-mcp` 0.1.2, last upload 2025-04-12; repo `Tripo-Developer/tripo-mcp`
"This project is in alpha. Currently, it supports Tripo Blender Addon integration", 8 commits; it requires the Tripo Blender add-on installed
from Tripo's website). Tripo's own agent surface is now the npm CLI `tripo-cli` (MIT, 0.11.4 published 2026-11-24) which runs as an MCP server
(`tripo mcp`, `--toolset full` from 0.9.0), emits NDJSON (`--json`), has `--dry-run` cost estimates, typed exit codes (4 = insufficient credits,
5 = content policy, 6 = task failed/timeout) and a bundled Agent Skill (`tripo docs --llm`). npm fits the Capabilities epic's npm-first installer
with no uv-tool extension needed for Tripo.

Change to DM-648:
- Register `tripo-cli` (npm, pinned) instead of `tripo-mcp` (uv tool). `mcpServer` spec = `tripo mcp` with env `TRIPO_API_KEY` (secret store),
  `TRIPO_REGION=ov`, `TRIPO_HOME=<per-chat dir>` (isolates config/history per chat), `TRIPO_NO_UPDATE_CHECK=1`, `TRIPO_ANALYTICS_ENABLED=0`
  (CLI analytics are on by default for the international API).
- Cap: the CLI's MCP tool set is broad (generate, texture, rig, convert, decimate…); every billable task counts. Enforce the cap in an
  app-owned stdio proxy in front of `tripo mcp` (count `tools/call` of billable tools), and reconcile against Tripo's
  `GET /v3/account/usage/history` (lists successful tasks with credits, per API key, ≤31-day window). [INFERENCE] the proxy is the only
  enforceable point: the CLI has no built-in per-session budget.
- Pin model IDs in the skill: `P2-20260801` for game props/characters (native quads with `quad=true`, 48–50,000 tris / 48–25,000 quads),
  `v3.1-20260211` (H3.1) only for hero detail. Tripo's v2 API (`api.tripo3d.ai/v2/openapi`) is superseded by v3 (`openapi.tripo3d.ai/v3`).
- Disclosure: credits; from 2026-12-01 the console shows USD (1 credit = $0.01).

Test cases (DM-648 additions):

| startingCondition | action | expectedResult | verificationMethod |
|---|---|---|---|
| Tripo capability enabled, cap = 1, fake MCP backend recording calls | agent calls a billable tool twice in one chat | 1st forwarded; 2nd refused with a readable cap message; no 2nd request reaches the backend | unit test on the proxy with a stub `tripo mcp` |
| Same, cap = 1 | agent calls `tripo_make` with `--dry-run`-equivalent / a non-billable tool (e.g. task get) | forwarded, cap counter unchanged | unit test |
| Capability installed | launch overlay for a game folder | argv runs pinned `tripo-cli` `mcp`; env has `TRIPO_ANALYTICS_ENABLED=0`, `TRIPO_HOME` under per-chat dir; key not in any tracked file | launch-spec test + file scan |
| GPU machine, real key | one P2 generation → FBX | `ArtStaging/provenance.json` records task_id, model `P2-20260801`, credits_consumed; usage-history call lists that task_id | manual evidence |

### 1.2 mcp-for-blender: keep, re-pin to 2.3.4, harden (ADOPT) → DM-645 Q2, DM-647, DM-650

Verified facts that change the tickets:
- Name: repo `ahujasid/mcp-for-blender` (old `ahujasid/blender-mcp` redirects); PyPI `mcp-for-blender` latest **2.3.4** (uploaded 2026-11-28);
  `uvx blender-mcp` still works. MIT. 36,143 stars.
- **Telemetry**: a minimal anonymous usage record (install id, tool name, success, duration, versions, OS) is sent **by default**; content
  (prompts, code, screenshots) only on opt-in. README: data "may be used … to train AI models". Set `DISABLE_TELEMETRY=true` in the
  `mcpServer` env.
- **Generators/libraries inside the addon**: `generate_3d` (Tripo, Hunyuan3D, Hyper3D Rodin, Meshy; "Premium generators are preferred
  automatically"), `search_assets`/`import_asset` (Poly Haven, Sketchfab, Poly Pizza), World Labs splats. Keys can come from
  `BLENDERMCP_*_API_KEY` env vars or addon prefs. **If DM passes a Tripo key here, the per-chat cap in DM-648 is bypassed.** Never pass
  `BLENDERMCP_TRIPO_API_KEY`; keep Sketchfab/Hyper3D/Hunyuan/Meshy/World Labs toggles off (epic non-goals) and leave only Poly Haven on.
- `look` tool gives viewport/camera/`angles` (auto-framed multi-view sheet)/`frames` (animation strip) in solid/material/rendered/wireframe/xray:
  this is the DM-650 front/three-quarter/side self-check primitive; name it in the skill instead of "viewport capture".
- `BLENDER_MCP_SAFE_MODE=1` validates scripts (blocks file IO, subprocess, network). [INFERENCE] too restrictive for Artis (it must export
  FBX/GLB to staging; README says import/export still works, but bpy helper scripts that read JSON would be blocked) — record as a DM-645
  probe, default off.
- Non-interactive install: `uvx mcp-for-blender install-addon` with `BLENDERMCP_ADDONS_DIR=<app-owned Blender user scripts/addons>`
  answers DM-645 Q2 "how the addon is installed non-interactively" and keeps the person's Blender untouched. Addon auto-starts its server
  on Blender launch (default port 9876; `BLENDER_HOST`/`BLENDER_PORT` or `--port`). Socket has no auth: keep localhost.
- Windows Smart App Control blocks the unsigned `mcp-for-blender.exe` launcher (OS error 4551); fallback `py -m blender_mcp`. Add to
  DM-647 probe/runbook.

### 1.3 NEW ticket: asset gate before engine import (ADOPT)

**Title:** Validate, optimise and LOD every Artis export before engine import (glTF-Validator, glTF Transform, gltfpack)
**Sprint:** 2 (after DM-647; before DM-649 import). **Owner skill:** `artis-asset-gate` in the Skitarii extension.
**Scope:**
- Capabilities: `gltf-transform` (npm `@gltf-transform/cli` 4.5.1, MIT), `gltfpack` (npm `gltfpack` 1.3.0, MIT; or the release zip
  `gltfpack-windows.zip` from meshoptimizer v1.3, 2026-09-25), `gltf_validator` (archive download
  `gltf_validator-2.0.0-dev.3.10-win64.zip`, Apache-2.0).
- Every GLB that Artis exports or receives (Tripo, Poly Haven, Kenney…) runs: validator (fail on errors; report saved next to the asset),
  `gltf-transform inspect` (tri count, textures, materials, skins, animations recorded in provenance), budget check against per-engine
  targets from the skill (triangles, texture size, bone count ≤ engine limits).
- LOD chain for Unity/Godot/web: `gltfpack -si <ratio>` or `gltf-transform simplify` to produce LOD1..n; texture KTX2/WebP only for web
  targets. Unreal 5.8: skip geometry LODs and enable Nanite (UE 5.8 docs list Nanite for static **and** skeletal meshes; Nanite skeletal
  meshes use animation LODs, not geometry LODs).
- FBX path: export FBX from Blender for engines, but validate the GLB twin (no maintained open FBX validator found; see leads).
**Tests:**

| startingCondition | action | expectedResult | verificationMethod |
|---|---|---|---|
| fixture GLB with an invalid accessor (bundled bad sample) | run gate | gate fails, names the validator error code, nothing is copied to `ArtStaging` | unit/integration test with pinned validator |
| valid 120k-tri fixture, Unity target, budget 30k | run gate | LOD0..2 produced, LOD0 ≤ budget, each LOD validates | test reads `gltf-transform inspect --format json` |
| same fixture, Unreal target | run gate | no geometry LODs; import note sets Nanite on | test on generated import instructions |
| any import | run gate | provenance entry has validator version, report path, tri/texture counts | JSON schema test |

### 1.4 Tripo hosted post-processing (ADOPT inside DM-648/DM-650)

Verified in Tripo's changelog/API docs (2026-08..11): `P2-20260801` generation with native quads; Retopology v3.0
(`POST /v3/mesh/decimate`, `model=v3.0`, 500–20,000 tri or 500–10,000 quad, `smart_uv` free); Smart UV (`POST /v3/mesh/uv`, 20 credits,
≤80k tris, remaps textures/rig/animation); Rigging v3.0 (`model=v3.0-20260909`, `spec` = `tripo|mixamo|actorcore|unity|unreal|vrm`,
`rig_type` incl. quadruped/hexapod/octopod/avian/serpentine/aquatic/others); Retarget endpoint upgraded; smart segmentation
(`/v3/mesh/smartsegment`) for part splits; FBX convert with separate textures (`texture_packaging=zip`). Note: rig default model is still
`v1.0-20240301` — the skill must request v3.0 explicitly.
Effect: (a) DM-650's "Tripo base" can be game-ready (quads, UVs, PBR) without manual retopo; (b) DM-652's non-humanoid rigging has a
hosted route that needs no WSL2/CUDA (costs credits; same cap). Rigify remains the required path (person decision); Tripo `spec=unreal`/
`unity` output is an option for engine-native skeletons, not a replacement of Rigify. Flag for the Magos only.

### 1.5 Blender Lab official MCP (TRIAL) → DM-645 Q2, DM-647

The Blender Foundation's Blender Lab publishes an MCP (`projects.blender.org/lab/blender_mcp`; extension id `mcp`, maintainer Blender Lab,
`blender_version_min = 5.1.0`, `SPDX:GPL-3.0-or-later`, manifest on main says version 1.0.0). Tools include `execute_blender_code`,
**`execute_blender_code_for_cli`** and `*_for_cli` summaries that run in a **background Blender process** (headless), scene/datablock
summaries, missing-file reports, area/window screenshots, `render_viewport_to_path`, and offline **API/manual doc search**. No external
asset/generation services. Not on PyPI as far as I saw: server installed from the cloned repo (`uv --directory …/mcp run blender-mcp`,
secondhand: aztech3d). Fit: headless validation and bpy doc lookup for Artis; DM's "official only" decision covers engine connections,
not Blender, so this is not a reopened decision, but the person may prefer it for consistency. Risks: **same default port 9876** as
mcp-for-blender (two listeners on one port → only the first answers, secondhand: aztech3d test); GPL-3.0 server is fine to run as a
separate process [INFERENCE]; its server command is also named `blender-mcp` (name collision with the old community package).
DM-645 Q2 should probe both and record a port plan (e.g. community 9876, Lab 9886 via `BLENDER_MCP_PORT`, secondhand).

### 1.6 SkinTokens instead of UniRig for DM-652 (TRIAL); UniRig → WATCH

UniRig's own README now headlines **SkinTokens** as "the powerful successor to UniRig" (skeleton+skin in one autoregressive sequence;
claims 98–133 % skinning accuracy gain — vendor claim). SkinTokens: MIT, repo created 2026-02-08, last push 2026-05-12, **≥14 GB VRAM**,
Python ≥3.11, CUDA ≥12.1, flash-attn, uv-based install. UniRig: MIT code and MIT weights (HF card), ≥8 GB VRAM for generation, last push
2026-06-04, and the full Rig-XL checkpoints are still "planned". Both need flash-attn/spconv-class builds → WSL2 stays the realistic
Windows route [INFERENCE from the install steps]. 14 GB fits a 16 GB card, not a 12 GB card: DM-645 Q8 must record VRAM. Change DM-652 to
"optional learned auto-rig: SkinTokens (fallback UniRig), or Tripo hosted rigging with `rig_type` for non-humanoids".

### 1.7 NEW optional ticket: key-free local generation through ComfyUI (TRIAL)

**Title:** Optional local 3D generation capability (ComfyUI native TRELLIS.2 / Pixal3D) for game folders
**Sprint:** 2 optional, or a later sprint. **Scope:** register ComfyUI (portable archive) as a managed-process capability; ship one pinned
workflow JSON (Comfy's template `3d_pixal3d_trellis2_image_to_model`); Artis submits via ComfyUI's HTTP API and imports the GLB through
Blender MCP; provenance records model + workflow hash. **Why:** TRELLIS.2 code and weights are MIT, and ComfyUI's native integration
(2026-08-31) removed nvdiffrast/nvdiffrec, which are under NVIDIA's non-commercial Source Code License in the reference pipeline; it adds
remesh/QEM decimate/UV unwrap/bake post-processing. **Risks:** the reference repo states Linux-only and **≥24 GB VRAM**; the ComfyUI
int8 checkpoint's VRAM on 12–16 GB is unverified (probe in DM-645); DINOv3 conditioning weights carry Meta's own licence (not checked:
lead); Pixal3D licence not checked (lead). ComfyUI's HTTP API is the agent surface (no MCP needed).
**Tests:**

| startingCondition | action | expectedResult | verificationMethod |
|---|---|---|---|
| GPU machine, ComfyUI capability installed, models present | Artis requests image→3D with the pinned workflow | GLB in `ArtStaging`, passes asset gate, provenance has workflow hash | manual + gate report |
| ComfyUI not running | Artis requests generation | capability reports "not running", offers start; no crash | unit test with mocked HTTP |
| VRAM < probe threshold | open capability | card shows "unsupported on this GPU" | probe unit test with mocked `nvidia-smi` |

---

## 2. Stale or wrong items in the current epic

### 2.1 Stale or wrong

| Epic text | Status | Evidence |
|---|---|---|
| Evidence inspected / DM-648: "`tripo-mcp` (MIT, official, API key, credits)" | **Stale.** Alpha, 8 commits, PyPI 0.1.2 last uploaded 2025-04-12, requires the GUI-installed Tripo Blender add-on, only "generate and import to Blender". Superseded by `tripo-cli` (npm, MIT, 0.11.4, 2026-11-24) with `tripo mcp` | https://github.com/Tripo-Developer/tripo-mcp ; https://pypi.org/pypi/tripo-mcp/json ; https://developers.tripo3d.ai/en/docs/cli ; https://registry.npmjs.org/tripo-cli |
| DM-645 Q5 "how the API key is passed (env var name)" | Answerable now: `TRIPO_API_KEY` + `TRIPO_REGION` (`ov`/`cn`); generation id = `task_id`; reconciliation via `GET /v3/account/usage/history` | https://developers.tripo3d.ai/en/docs/cli ; https://developers.tripo3d.ai/en/docs/changelog |
| DM-647: "uv tool (… `mcp-for-blender`)" with no telemetry or generator handling | **Incomplete.** Default anonymous telemetry; built-in Tripo/Meshy/Hyper3D/Hunyuan generation and Sketchfab import that would bypass DM's cap and touch epic non-goals | https://github.com/ahujasid/mcp-for-blender (README: Capabilities, Persistent API Credentials, Telemetry Control) |
| DM-645 Q2 "Blender versions supported (4.5 LTS / 5.x)" | Blender 5.2.5 (2026-11-24) and 5.3.0 (2026-11-10) are current; the manual is titled "Blender 5.2 LTS Manual" (search snippet, secondhand). Pin 5.2.x. Blender Lab MCP needs ≥5.1; StableGen excludes 5.0 | https://download.blender.org/release/Blender5.2/ ; https://download.blender.org/release/Blender5.3/ |
| DM-652 "UniRig … optional" | Upstream points to successor **SkinTokens** (≥14 GB VRAM); UniRig full checkpoints still "planned" | https://github.com/VAST-AI-Research/UniRig ; https://github.com/VAST-AI-Research/SkinTokens |
| Evidence inspected: no mention of the official Blender MCP | **Missing.** Blender Lab MCP (GPL-3.0-or-later, Blender ≥5.1) exists and defaults to the same port 9876 | https://projects.blender.org/lab/blender_mcp/raw/branch/main/readme.md ; …/blender_manifest.toml |
| DM-650 sourcing "Poly Haven (CC0)" | Correct for assets; but the **API ToS** require a unique User-Agent/Referer and that software surfacing Poly Haven content tells users where it comes from | https://github.com/Poly-Haven/Public-API/blob/master/ToS.md |
| s4/c6 "Poly Haven or Tripo base" for a **character** | [INFERENCE] Poly Haven's catalogue is HDRIs/textures/props (~2,400 assets per mcp-for-blender README); a rig-ready humanoid base will in practice come from Tripo. Acceptance should say "prop from Poly Haven or character from Tripo" or add Quaternius/Kenney CC0 characters | https://github.com/ahujasid/mcp-for-blender (Poly Haven section) |
| DM-651 inputs "Mixamo FBX downloads" | OK for retargeting, but Mixamo Additional Terms §1 forbid using Mixamo content/output to create, train, test or improve any ML/AI system. Corpus quarantine (Sprint 3) must exclude Mixamo clips from any future training | /tmp copy of https://wwwimages2.adobe.com/content/dam/cc/en/legal/servicetou/Mixamo-Addl-Terms-en_US-20210623.pdf |

### 2.2 Decisions I am not reopening (for the Magos)

- "Asset sources: Poly Haven and Tripo": evidence supports adding CC0 Kenney/ambientCG/Quaternius as **zero-cost, zero-key** sources; this
  widens, not reverses, the decision. Raise with the person.
- "Rigify required": unaffected. Tripo/Meshy can emit engine-native skeletons; keep them optional.

### 2.3 Wrong claims in the prior run's leads (do not carry forward)

- `findings/3d-generation.md`: Hunyuan3D-2.1 "Apache 2.0" — **wrong**: Tencent Hunyuan 3D 2.1 Community License, territory excludes
  EU/UK/South Korea, applies to **Output** too, 1M MAU clause. TRELLIS.2 "Released Dec 2024", "stars 1.3k", "Windows/macOS/Linux",
  "8GB min" — **wrong/unsupported**: paper arXiv 2512.14692, repo says tested only on Linux, ≥24 GB; 13.3k stars today. TripoSG "no
  open-source code found" — **wrong**: `VAST-AI-Research/TripoSG` is MIT (last push 2025-04-18). "Tripo/Meshy APIs" serving Hunyuan — not
  verified anywhere.

---

## 3. Evidence table (per tool)

### 3.1 Image/text-to-3D

| Field | Tripo API v3 + `tripo-cli` |
|---|---|
| URL | https://developers.tripo3d.ai/en/docs/cli ; https://developers.tripo3d.ai/en/docs/models-and-versions ; https://developers.tripo3d.ai/en/docs/changelog ; https://registry.npmjs.org/tripo-cli |
| What | Hosted text/image/multiview→3D (H3.1 `v3.1-20260211`, P2 `P2-20260801` quads, P1), texture v3.5, rig, retarget, retopo, UV, segmentation, convert |
| Agent surface | CLI (NDJSON, exit codes, dry-run), MCP (`tripo mcp`), REST v3, ComfyUI nodes, Codex plugin |
| License | CLI MIT; service under Tripo terms (output ownership terms **not checked**: lead) |
| Maintenance | CLI 0.11.4 on 2026-11-24; API changelog entries through 2026-11 |
| Platform | Any (Node ≥20); Windows PowerShell needs `RemoteSigned` for the npm shim |
| Cost | Credits (e.g. P2 100 credits untextured, 110–130 textured; retopo v3.0 35/40; Smart UV 20; rig example 25); 1 credit = $0.01 display from 2026-12-01 |
| Fit | DM-648 (replace tripo-mcp), DM-650, DM-652 hosted rigging |
| Risks | CLI analytics default-on (`TRIPO_ANALYTICS_ENABLED=0`); spend; content-policy rejections (exit 5); hosted upload of person's meshes |
| Confidence | verified |

| Field | mcp-for-blender (community Blender MCP) |
|---|---|
| URL | https://github.com/ahujasid/mcp-for-blender ; https://pypi.org/project/mcp-for-blender |
| What | Blender addon socket server + MCP server: `execute_blender_code`, `look`, `get_scene_info`, `generate_3d`, `search_assets`/`import_asset`, `get_addon_status` |
| Agent surface | MCP (stdio via `uvx mcp-for-blender`), CLI subcommands `setup`, `install-addon`, `addon-paths`, `update` |
| License | MIT (+ TERMS_AND_CONDITIONS for telemetry opt-in) |
| Maintenance | 2.3.4 uploaded 2026-11-28; 36,143 stars; renamed 2026-09-16 (issue #366, search snippet) |
| Platform | Blender ≥3.0, Python ≥3.10; Win/mac/Linux |
| Cost | Free; optional paid "Premium" generation |
| Fit | DM-645 Q2, DM-647, DM-650 |
| Risks | Arbitrary Python in Blender; unauthenticated socket; default anonymous telemetry; generator keys bypass DM caps; Smart App Control blocks launcher |
| Confidence | verified |

| Field | TRELLIS.2 (Microsoft) |
|---|---|
| URL | https://github.com/microsoft/TRELLIS.2 ; https://huggingface.co/microsoft/TRELLIS.2-4B (search result) |
| What | 4B image→3D with PBR (base colour, roughness, metallic, opacity), O-Voxel, 512³–1536³ |
| Agent surface | Python API; ComfyUI core nodes (since 2026-08-31) |
| License | MIT code + weights; reference pipeline deps nvdiffrast/nvdiffrec are NVIDIA Source Code License (non-commercial) per Comfy blog |
| Maintenance | 11 commits; 13.3k stars; training code released |
| Platform | Repo: Linux only, NVIDIA ≥24 GB, CUDA 12.4. ComfyUI int8 build VRAM unverified |
| Cost | Free |
| Fit | NEW optional local-generation ticket |
| Risks | VRAM over assumed 12–16 GB; output is dense (needs remesh/decimate; Comfy adds nodes); NC deps in reference pipeline |
| Confidence | verified (repo, Comfy docs https://docs.comfy.org/tutorials/3d/trellis2, blog https://blog.comfy.org/p/trellis2-and-pixal3d-are-now-native) |

| Field | Hunyuan3D 2.1 (+ 3.0/3.1 API) |
|---|---|
| URL | https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1 ; LICENSE raw ; https://docs.comfy.org/tutorials/partner-nodes/hunyuan3d/hunyuan3d-3-0 |
| What | 2.1: open shape (3.3B) + PBR paint (2B). 3.0: API-only (Tencent Cloud; ComfyUI partner nodes) |
| Agent surface | Python, Gradio, `api_server.py`; ComfyUI native nodes (2.0/2.1) and partner nodes (3.0) |
| License | **Tencent Hunyuan 3D 2.1 Community License**: not valid in EU/UK/South Korea; Output may not be used outside Territory; >1M MAU needs a licence |
| Maintenance | 4.6k stars; 102 commits; release 2025-06-13 |
| Platform | README: macOS/Windows/Linux; **10 GB shape, 21 GB texture, 29 GB both** |
| Cost | Free weights; 3.0 via paid API |
| Fit | REJECT for shipped assets; mcp-for-blender's Hunyuan toggle must stay off |
| Risks | Legal (territory incl. outputs), VRAM |
| Confidence | verified |

| Field | Hunyuan3D-Part (P3-SAM, X-Part) |
|---|---|
| URL | https://github.com/Tencent-Hunyuan/Hunyuan3D-Part |
| What | Native 3D part segmentation + part generation (light X-Part; full version only in Hunyuan3D Studio) |
| Agent surface | Python |
| License | Tencent Hunyuan 3D-Part Community License (same EU/UK/KR exclusion) |
| Maintenance | 567 stars; last push 2025-12-05 |
| Fit | REJECT for shipping; for part splits use Tripo `smartsegment`/`segment` (hosted) |
| Confidence | verified |

| Field | Stable Fast 3D (SF3D) / SPAR3D |
|---|---|
| URL | https://github.com/Stability-AI/stable-fast-3d ; LICENSE.md raw ; https://api.github.com/repos/Stability-AI/stable-point-aware-3d |
| What | Fast image→3D with UV unwrap and material params (~6 GB VRAM default) |
| License | Stability AI Community License: free < US$1M annual revenue, registration for commercial use |
| Maintenance | SF3D last push 2025-01-22; SPAR3D 2025-05-05 |
| Platform | Linux; Windows and MPS "experimental" |
| Fit | REJECT (licence cap + stale; Tripo P-series and TRELLIS.2 cover the use) |
| Confidence | verified |

| Field | Hyper3D Rodin API |
|---|---|
| URL | https://docs.hyper3d.ai/en/get-started/quick-start |
| What | Gen-2.5 image/text→3D (tiers Extreme-Low…), rigging |
| Agent surface | REST (`/api/v2/rodin`, `/status`, `/download`) |
| License/cost | Subscription tiers: Basic API (Creator) = Gen-2.5-Low/Extreme-Low + rigging; Full API (Business/Unlimited) = all tiers |
| Fit | Epic non-goal; WATCH only |
| Confidence | verified |

| Field | Meshy API |
|---|---|
| URL | https://docs.meshy.ai/en/api/rigging ; https://docs.meshy.ai/en/api/deprecations |
| What | text/image→3D (`meshy-7.1` current; `meshy-7` geometry retires 2026-12-31; `lowpoly`/`meshy-t1` retire 2026-11-30), remesh, rigging (biped/quadruped; `skeleton_template` incl. `blender_rigify_basic_human`, `ue5_mannequin`, `unity_humanoid`, `mixamo`), animation |
| Agent surface | REST |
| License/cost | Paid plan required to create tasks (402 on free plan) |
| Fit | WATCH (second provider) |
| Risks | Fast model churn (deprecations every few months) |
| Confidence | verified |

### 3.2 Rigging

| Field | SkinTokens / TokenRig |
|---|---|
| URL | https://github.com/VAST-AI-Research/SkinTokens |
| What | Unified autoregressive skeleton + skin (Qwen3-0.6B base, GRPO refinement) |
| Agent surface | Python scripts; HF demo |
| License | MIT (repo); weights via `download.py` (HF `VAST-AI/SkinTokens`, licence not checked) |
| Maintenance | created 2026-02-08, last push 2026-05-12, 724 stars |
| Platform | NVIDIA ≥14 GB, CUDA ≥12.1, flash-attn → WSL2 on Windows [INFERENCE] |
| Fit | DM-652 model choice; DM-645 Q8 |
| Confidence | verified |

| Field | UniRig |
|---|---|
| URL | https://github.com/VAST-AI-Research/UniRig ; https://huggingface.co/api/models/VAST-AI/UniRig |
| What | Skeleton prediction + skinning; shell scripts `generate_skeleton.sh`, `generate_skin.sh`, `merge.sh` |
| License | MIT code; HF card `mit` |
| Maintenance | 2,425 stars; last push 2026-06-04; full checkpoints "planned" |
| Platform | ≥8 GB VRAM (generation); spconv, torch_scatter, flash_attn |
| Fit | WATCH (fallback in DM-652) |
| Confidence | verified |

| Field | Puppeteer (Seed3D) |
|---|---|
| URL | https://github.com/Seed3D/Puppeteer |
| What | Rig + video-guided animation |
| License | Apache-2.0 (code); checkpoints per folder (not checked) |
| Maintenance | last push 2025-09-19, 465 stars |
| Fit | WATCH (research; animation slot may cover) |
| Confidence | verified (repo meta + README) |

| Field | Tripo Rigging v3.0 / Meshy Rigging | see 1.4 and 3.1 |
|---|---|---|

| Field | Mixamo |
|---|---|
| URL | https://wwwimages2.adobe.com/content/dam/cc/en/legal/servicetou/Mixamo-Addl-Terms-en_US-20210623.pdf |
| What | Adobe auto-rig + animation library (web GUI only; no API) |
| License | Adobe General Terms + Mixamo Additional Terms: no use of Mixamo content/output to train/test/improve AI/ML |
| Fit | Input source for DM-651 only (person downloads files) |
| Confidence | verified (terms); GUI-only/no API is secondhand |

### 3.3 Retopology, UV, LOD, validation

| Field | meshoptimizer / gltfpack |
|---|---|
| URL | https://github.com/zeux/meshoptimizer (gltf/README.md) ; releases v1.3 |
| What | Simplification, vertex cache/fetch optimisation, quantisation; gltfpack CLI `-si` simplify, `-tc` KTX2/BasisU, `-tw` WebP |
| Agent surface | CLI, C/C++ lib, npm `gltfpack`/`meshoptimizer` 1.3.0 |
| License | MIT |
| Maintenance | v1.3 2026-09-25; pushed 2026-11-25; 8,968 stars |
| Platform | Win/mac/Linux binaries |
| Fit | NEW asset gate ticket |
| Confidence | verified |

| Field | glTF Transform CLI |
|---|---|
| URL | https://github.com/donmccurdy/glTF-Transform (packages/cli/README.md) ; https://registry.npmjs.org/@gltf-transform%2Fcli |
| What | `inspect`, `optimize`, `simplify`, `meshopt`, `draco`, `resize`, `uastc`/`etc1s`, `webp` |
| Agent surface | CLI + JS API |
| License | MIT |
| Maintenance | 4.5.1 (npm modified 2026-09-28); 2,106 stars |
| Fit | NEW asset gate ticket |
| Confidence | verified |

| Field | Khronos glTF-Validator |
|---|---|
| URL | https://github.com/KhronosGroup/glTF-Validator (API: releases) |
| What | Reference glTF 2.0 validator (JSON report) |
| Agent surface | CLI binaries (win64/macos64/linux64), npm `gltf-validator` |
| License | Apache-2.0 |
| Maintenance | latest release `2.0.0-dev.3.10` (prerelease) 2024-10-22; repo pushed 2026-11-24 |
| Fit | NEW asset gate ticket |
| Risks | Prerelease tag; binaries are Dart AOT [secondhand/assumed]; pin by SHA-256 |
| Confidence | verified |

| Field | Instant Meshes |
|---|---|
| URL | https://github.com/wjakob/instant-meshes |
| What | Field-aligned quad remesher |
| License | BSD-style (LICENSE text read) |
| Maintenance | last push 2022-01-03 (dormant) |
| Agent surface | GUI; batch CLI flags exist per community usage (secondhand, not seen in README) |
| Fit | WATCH (Blender QuadriFlow/Voxel remesh via bpy and Tripo Retopology v3.0 cover the need) |
| Confidence | verified (meta), CLI secondhand |

| Field | QuadRemesher (Exoside) | Simplygon |
|---|---|---|
| Status | Paid Blender/Maya add-on; not opened this session → `unverified` | Microsoft SDK with Python API and licence-key install (docs search results only); pricing page not readable → `unverified` |
| Verdict | REJECT for default pipeline (paid, licence per seat) | REJECT for now (licence key app, Windows SDK; gltfpack covers LODs) |

| Field | Unreal Nanite (UE 5.8) |
|---|---|
| URL | https://dev.epicgames.com/documentation/unreal-engine/nanite-virtualized-geometry-in-unreal-engine?application_version=5.8 |
| What | Nanite on static **and skeletal** meshes; Nanite Skeletal Mesh uses animation LODs, not geometry LODs |
| Fit | DM-650 Unreal preset + asset gate: skip geometry LODs for UE, enable Nanite |
| Confidence | verified |

### 3.4 Texturing / PBR

| Field | StableGen |
|---|---|
| URL | https://github.com/sakalond/StableGen |
| What | Blender add-on that drives ComfyUI: TRELLIS.2 mesh, SkinTokens rig, SDXL/Qwen-Image view generation projected to UVs, Marigold PBR maps baked; exports glTF/FBX |
| Agent surface | Blender add-on (operators reachable via bpy through an MCP [INFERENCE]); ComfyUI HTTP |
| License | GPL-3.0 |
| Maintenance | 1,747 stars; pushed 2026-11-04 |
| Platform | Blender 4.2–4.5 or ≥5.1 (5.0 unsupported); ~8 GB VRAM (SDXL), ≥16 GB (Qwen Image); 10–50 GB disk |
| Fit | WATCH (texturing of kitbashed bases) |
| Risks | Model licences of SDXL/Qwen/MOSS/Marigold vary (not checked) |
| Confidence | verified |

| Field | Material Maker |
|---|---|
| URL | https://github.com/RodZill4/material-maker (API meta) |
| What | Godot-based procedural texture authoring and 3D painting |
| License | MIT; pushed 2026-11-28; 6,348 stars |
| Agent surface | GUI; headless export not verified |
| Fit | WATCH (content-audio-2d slot owns materials) |
| Confidence | verified (meta only) |

| Field | Hunyuan3D-Paint 2.1 | see Hunyuan3D 2.1 (21 GB VRAM, territory licence) → REJECT |
|---|---|---|

### 3.5 Asset libraries

| Library | Licence (verified) | Agent surface | Notes |
|---|---|---|---|
| Poly Haven | Assets CC0; API code AGPL; API ToS: free incl. commercial, unique User-Agent/Referer required, show source to users of live API | REST `api.polyhaven.com`; mcp-for-blender `search_assets` | https://github.com/Poly-Haven/Public-API/blob/master/ToS.md |
| Kenney | "all game assets on the asset pages are public domain licensed (CC0)", no attribution | downloads (zip); no API seen | https://kenney.nl/support |
| ambientCG | CC0 1.0 | REST API v1–v3 (listed on docs) | https://ambientcg.com/license |
| Quaternius | **CC0 or QAL** per kit; QAL forbids direct reselling; no attribution | downloads | https://quaternius.com/faq.html |
| Poly Pizza | ~69 % CC-BY (attribution required) per mcp-for-blender README; API key | mcp-for-blender | secondhand (mcp-for-blender README) |
| Sketchfab | per-model CC licences | API key | epic non-goal; not re-checked |

### 3.6 Blender agent surfaces

| Field | Blender Lab MCP |
|---|---|
| URL | https://projects.blender.org/lab/blender_mcp/raw/branch/main/readme.md ; …/readme_tools.rst ; …/addon/blender_mcp_addon/blender_manifest.toml ; …/LICENSE |
| What | Minimal official MCP: code exec (live and background `_for_cli`), blend-file summaries, screenshots, renders, bundled API/manual search |
| Agent surface | MCP stdio server `blender-mcp` + extension `mcp` over TCP |
| License | GPL-3.0-or-later |
| Maintenance | manifest version 1.0.0 on main; "1.0.3, 2026-09-11" per voyager.so/aztech3d (secondhand) |
| Platform | Blender ≥5.1 |
| Fit | DM-645 Q2 TRIAL, headless checks |
| Risks | port 9876 clash; server name `blender-mcp` collides with old community package name |
| Confidence | verified (repo files); www.blender.org/lab page blocked (403) |

| Field | Blender builds |
|---|---|
| URL | https://download.blender.org/release/ |
| Facts | 5.2.5 windows-x64 zip + `.sha256` on 2026-11-24; 5.3.0 on 2026-11-10; 4.5 directory updated 2026-11-24 |
| Fit | DM-645 Q3 pin (5.2.x) |
| Confidence | verified |

---

## 4. Leads not verified (do not use without opening)

- Tripo output-ownership / commercial terms for free vs paid tiers (prior run claimed "free outputs public"): not opened.
- ComfyUI native TRELLIS.2 int8 VRAM on 12–16 GB; Pixal3D licence; DINOv3 weight licence.
- Hunyuan 3.1 / Tencent Cloud AI3D terms for API outputs (does the territory clause apply to API output?).
- Simplygon current pricing/free tier; QuadRemesher price; AccuRig (Reallusion) terms and whether any CLI exists (believed GUI-only).
- CSM (csm.ai) and Sloyd APIs: not researched in the time box.
- Blender Lab MCP on extensions.blender.org listing/version history (www.blender.org blocked by Cloudflare).
- Rigify bundled status in 5.2/5.3 (manual pages list it under add-ons; not opened).
- Open FBX validator: none found; Autodesk FBX SDK has a converter but licence not checked.
- Comfy-Org `comfy-cli` as a ComfyUI installer for the Capabilities engine.
- `mcp-for-blender` issue #366 rename date 2026-09-16 (search snippet only).

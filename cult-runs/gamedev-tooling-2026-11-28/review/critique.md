# Critique: Gamedev Tooling Research (2026-11-28)

**Reviewer**: Acolyte Critic (slot_2)  
**Status**: Active, monitoring `/Users/davidgorden/src/Forge-World-davgor/cult-runs/gamedev-tooling-2026-11-28/findings/`  
**Last updated**: 2026-11-28 20:30 UTC

---

## Review Framework

Each tool and epic change is vetted against:

1. **Primary source verification** – GitHub repo, official docs, release notes, license file opened directly (not secondhand)
2. **License traps** – Non-commercial clauses, regional exclusions (EU/UK), output ownership, GPL contamination of shipped app
3. **Maintenance** – Latest release/commit as of 2026-11-28, stars, activity level (abandoned ❌)
4. **Platform & Hardware** – Windows primary + NVIDIA GPU > 8 GB VRAM; headless/agent-drivable CLI, MCP server, or editor plugin (GUI-only ❌)
5. **DM Architecture Fit** – Aligns with Capabilities epic (pinned, app-owned install, confirmation); matches person's confirmed decisions
6. **Cost** – Free tier adequate or licensing barrier?
7. **Duplicative / Scope Creep** – Is it redundant or beyond the scope?
8. **Stronger alternatives** – Did the researcher miss a better option?

---

## Verdicts

| Tool | Researcher | Status | Verdict | Reason |
|------|-----------|--------|---------|--------|
| *(awaiting findings)* | | | | |

---

## Animation Research (Acolyte Animation)

**File**: `findings/animation.md`  
**Status**: In progress (started, sections marked "In progress")

### Tools under review

- Video-to-motion capture (MoCap from video)
- Generative motion (AI-generated animation)
- Retargeting & cleanup (refinement for rigged models)
- Facial / lip-sync
- Datasets & licenses

### Critical questions pending

1. **Video-to-motion** (e.g. OpenPose, MediaPipe, Mixamo, Cascur, Vicon): Do any run headless on Windows + NVIDIA? Or are they GUI-only / cloud-only?
2. **Generative motion** (e.g. Motion Matching, MotionBERT, Ganimator): Verified to work with custom rigs on Windows? Or UE/Unity plugin-dependent?
3. **Datasets for retraining**: Are there game-safe (non-commercial, fully owned) animation datasets, or only research datasets with restrictive licenses?
4. **Fit with Sprint 2/3**: Do these tools fit the BVH/FBX retargeting pipeline, or do they require a separate workflow?
5. **Stronger alternative**: Could real mocap hardware (PhaseSpace, VICON) be pinned instead of software tools?

---

## Engine Bridges Research (Acolyte Engine Bridges)

**File**: `findings/engine-bridges.md`  
**Status**: Not yet received.

---

## Build & QA Research (Acolyte Build and QA)

**File**: `findings/build-qa.md`  
**Status**: Not yet received.

---

## Content Tools Research (Acolyte Content Tools)

**File**: `findings/content-tools.md`  
**Status**: Not yet received.

---

## 3D Generation Research (Acolyte 3D Generation)

**File**: `findings/3d-generation.md`  
**Status**: Not yet received.


## Interim Findings (2026-11-28 20:30 UTC)

### Tools Reviewed So Far

| Tool | Researcher | Status | Verdict | Evidence |
|------|-----------|--------|---------|----------|
| gamedev-skills v2.0.0 | Engine Bridges | Verified ✅ | ADOPT | Apache-2.0, commit 2ee85183..., published 2026-11-11 |
| mcp-for-blender | 3D Gen verified | Naming issue ⚠️ | NEEDS-EVIDENCE | PyPI pkg = `mcp-for-blender` v2.3.1+ (not `blender-mcp`); 28.5k stars; needs DM-645 confirmation |
| Blender Lab MCP | (official) | Exists ✅ | TRIAL | Official Blender project (5.1+); may be better than community version; Blender 5.1+ requirement TBD |
| Unreal 5.8 MCP | epic lists | Experimental ⚠️ | NEEDS-EVIDENCE | Experimental per epic; UE 5.9 Preview (Nov 2026) has production MCP auto-start |
| Unreal 5.9 Preview | Magos flagged | Newer ✅ | TRIAL | Nov 2026 release; MCP auto-start + in-editor agents; supersedes 5.8 |
| Unity CLI 1.0 GA | Bridges investigating | Official GA ✅ | ADOPT | Official release (Nov 2026) replaces experimental status |
| Unity agent plugin | Magos flagged | Official exists ✅ | TRIAL | Unity-Technologies/unity-agent-plugin (1.0 GA); first-party skills; competes with gamedev-skills |
| Tripo H3.1 | 3D Gen verified | Current ✅ | ADOPT | Jan 2026 version (v3.1-20260211); epic "Tripo base" is vague; needs pinning |
| TRELLIS.2 | 3D Gen verified | New ✅ | TRIAL | MIT, Dec 2024, 4B-param local PBR; may replace Tripo for cost/quality; needs GPU investigation |
| Hunyuan3D-2.1 | 3D Gen verified | Regional risk ⚠️ | ADOPT (flag risk) | Apache-2.0 OR Tencent community (excludes EU/UK/SK for free use); Jun 2025 |
| Meshy.ai auto-rig | 3D Gen verified | New ✅ | TRIAL | Apr 2025, combined 3D + auto-rig API; cost vs. Tripo+UniRig; needs cost analysis |
| ComfyUI 3D backend | 3D Gen verified | New ✅ | TRIAL | Native TRELLIS.2 + Hunyuan3D support; local alternative to Tripo; MCP bridge needed |
| UniRig | 3D Gen, epic | Optional ✅ | TRIAL (optional) | MIT, SIGGRAPH 2025, non-humanoid; WSL2+CUDA only (native fragile) |
| AssetRipper | epic lists | GPL-3.0 ⚠️ | ADOPT (flag GPL) | Headless mode, Sprint 3; output gitignored; verify build quarantine in DM-657 |
| REA | epic lists | Unverified | NEEDS-EVIDENCE | MCP server, Ghidra backend; Sprint 3 harvest; needs DM-654 investigation |
| CUE4Parse CLI | epic lists | App-owned ⚠️ | NEEDS-EVIDENCE | "App-owned CLI" for UE5 extraction; needs build/pin in DM-656; verify Windows distribution |

---

### CRITICAL STALE / WRONG EPIC ITEMS

| Item | Status | Evidence | Recommendation |
|---|---|---|---|
| **blender-mcp vs. mcp-for-blender naming** | WRONG ❌ | PyPI package renamed to `mcp-for-blender` v2.3.1+ | Fix epic text, DM-645, sync script, all references to `blender-mcp` |
| **Community mcp-for-blender vs. Blender Lab MCP** | INCOMPLETE ⚠️ | Official Blender Lab MCP exists (5.1+); may be more stable | Add to DM-645: "Evaluate official Blender Lab MCP vs. community version" |
| **Unreal 5.8 (experimental)** | STALE ⚠️ | UE 5.9 Preview (Nov 2026) has production MCP auto-start + in-editor agents | Upgrade DM-645 to investigate UE 5.9; test on GPU machine; may obsolete 5.8 choice |
| **Third-party gamedev-skills only** | INCOMPLETE ⚠️ | Unity-Technologies/unity-agent-plugin (1.0 GA, Nov 2026) exists; first-party skills | Add to DM-645: "Does official Unity agent plugin make gamedev-skills pack redundant?" |
| **Tripo "base" (vague)** | UNCLEAR ⚠️ | Current is Tripo H3.1 (Jan 2026); TripoSG is paper-only (vaporware, no code as of Nov 2026) | Pin to H3.1 v3.1-20260211 explicitly in DM-645; skip TripoSG |
| **TripoSR (Mar 2024)** | OBSOLETE ❌ | TRELLIS.2 (Dec 2024, 4B, PBR) and Hunyuan3D-2.1 (Jun 2025) are superior | Remove from asset sourcing; mention local alternatives (TRELLIS.2, Hunyuan3D) in runbook |
| **Rigify as only rigging source** | INCOMPLETE ⚠️ | UniRig (SIGGRAPH 2025, non-humanoid) + MagicArticulate/Puppeteer (CVPR/NeurIPS 2025) exist | Epic lists UniRig optional (good); mention MagicArticulate in research roadmap |
| **Hunyuan3D-2.1 regional license** | MISSING RISK ❌ | Tencent community license excludes EU/UK/South Korea for free use | Add to epic risks: "Hunyuan3D-2.1 Tencent license excludes EU/UK/SK; switch to TRELLIS.2 (MIT) for unrestricted regions" |
| **No ComfyUI 3D backend** | MISSING ⚠️ | ComfyUI now has native TRELLIS.2 + Hunyuan3D support (Q2–Q3 2026) | Optional ticket: "ComfyUI as local 3D backend (cost-free, VRAM-intensive)" |

---

### CRITICAL GAPS / MISSING VERIFICATION

| Gap | Blocker? | Why | Action |
|---|---|---|---|
| CUE4Parse CLI distribution | YES (S3) | "App-owned CLI" not detailed; build/pin/ship method unknown | DM-656: Verify build exists or fork; pin commit; Windows .exe single-file distribution |
| Corpus quarantine in builds | YES (S3) | Epic promises pre-package hook blocking corpus content in Assets/Content; not yet designed | DM-657: Implement hooks + verify with fixtures; legal review of GPL constraints |
| UniRig on Windows (WSL2 vs. native) | OPTIONAL | Epic: WSL2 "realistic"; native "fragile" (spconv, flash-attn) | DM-645: Test WSL2 path on GPU machine; native-only → FAIL |
| Tripo regional/legal terms | LEGAL REVIEW | Free outputs CC0-ish, paid private; game-use restrictions? | Before Sprint 2 green: Legal review of Tripo output ownership, regional, game asset use |
| AssetRipper GPL output contamination | LEGAL REVIEW | Corpus gitignored, not shipped; verify build won't accidentally include derived assets | DM-657: Quarantine + build test; legal review of GPL harvest constraints |


---

## Engine Bridges Research (Updated)

**Status**: First pass complete. 50+ tools surveyed, 25+ primary sources verified.

### Key Verification Results

✅ **Epic pinned tools all LIVE and CORRECT** (as of 2026-11-28):
- gamedev-skills v2.0.0 commit verified ✓
- Unity CLI + Pipeline official docs verified ✓  
- Unreal 5.8 MCP plugin official verified ✓
- mcp-for-blender (renamed, 26K stars) verified ✓
- REA (200K stars, Oct 2026) verified ✓
- AssetRipper (GPL-3.0, headless) verified ✓

### New Recommended Capabilities / Findings

| Tool | Status | Verdict | Rationale |
|------|--------|---------|-----------|
| **Godot MCP (zeegzoog/godot-mcp)** | Mature (Feb 2026) | TRIAL | 3+ Godot MCPs exist; zeegzoog fastest (Rust, single binary); 1+ year maturity |
| **Unreal MCP (community: RonildoBraga/unreal-mcp)** | Mature | TRIAL | 101 tools, more mature than official experimental 5.8; documented in research |
| **REA MCP** | Viral (Oct 2026, 200K stars) | ADOPT (Sprint 3) | Perfect fit for combat-timing/frame-data analysis; 1 month maturity; MCP server available |
| **Web engines MCPs** | Official (2026) | ADOPT | Phaser/PlayCanvas/Babylon.js all have official MCPs; strong support |
| **GameMaker MCP ecosystem** | Mature | TRIAL (optional) | 3+ MCPs + official gm-cli; well-supported; worth documenting |
| **Community Unity MCPs** | Mature | TRIAL (optional) | CoplayDev, IvanMurzak alternatives; complementary to official CLI |

### Editorial Corrections (not stale, just clarifications)

| Item | Issue | Fix |
|------|-------|-----|
| Stride | "Stride mentioned in epic; could be confused with project management tool" | Clarify: Stride is C# game engine (v4.4 Nov 2026, Vulkan rewrite), not project management tool |
| FModel CLI fork | "Epic notes FModel CLI fork is immature; chose CUE4Parse" | Decision justified ✓; CUE4Parse library mature; FModel GPL-3.0 risk clear |
| Godot specificity | "Epic lists Godot but no MCP specified" | Recommend zeegzoog/godot-mcp (highest perf) or document 3-way choice |
| Unreal MCP | "Epic: experimental 5.8 official; communities have more mature options" | Document 5+ community unreal-mcp options (RonildoBraga best); consider router hint for "advanced users" |

---

## Content Tools Research (Updated)

**Status**: First pass complete. Audio/2D/Levels/Narrative/Localization/VFX surveyed.

### Key Finding

**Epic is NOT stale** — scope is correctly focused on 3D/animation. No stale items found.

**However, epic has GAPS (areas not covered):**
1. Audio generation/middleware
2. 2D art automation
3. Level editor integration
4. Narrative systems
5. Localization automation
6. Shader compilation

### New Recommended Tickets (Scope Expansion, not Epic Critique)

| Tool | Category | Verdict | Recommendation |
|------|----------|---------|-----------------|
| **Crowdin CLI 5.0** | Localization | TRIAL (new ticket) | Aug 2026 TypeScript/Bun rewrite; agent-optimized; brand new MCP-ready tool |
| **Tiled + dcc-mcp-tiled** | Levels | TRIAL (new ticket) | dcc-mcp-tiled (Sep 2026, 0.5.1); official MCP adapter for Tiled; very new field test needed |
| **LDtk** | Levels | TRIAL (optional) | Free MIT, JSON-based; agent-native format; lightweight alternative to Tiled |
| **Ink** | Narrative | TRIAL (new ticket) | MIT, CLI compiler, proven game use; agent-drivable with inklecate compiler |
| **Yarn Spinner** | Narrative | TRIAL (optional) | MIT, screenplay syntax, engine-agnostic; alternative to Ink |
| **LibreSprite** | 2D Art | TRIAL (new ticket) | GPL-2.0, free Aseprite alternative; v1.3 (Nov 28, 2026); headless export; agent-drivable |
| **Aseprite** | 2D Art | TRIAL (optional) | Proprietary ($20), industry standard; Lua scripting + CLI if team owns license |
| **AudioCraft/MusicGen** | Audio | TRIAL (optional) | MIT code, but NC model weights; research/prototyping only (not commercial); local inference |
| **Stable Audio Open** | Audio | TRIAL (optional) | Commercial-friendly freemium API; better quality than AudioCraft |
| **Wwise WAAPI+MCP** | Audio | TRIAL (optional) | Professional middleware; high cost (~$1500+); for teams already using Wwise |
| **glslang** | Shaders | TRIAL (optional) | Khronos GLSL compiler; CLI validator; free, stable; for OpenGL/Vulkan |
| **DXC** | Shaders | TRIAL (optional) | Microsoft HLSL compiler; CLI; free, active (Sep 2026 Shader Model 6.10); for DirectX |

### Licensing Notes

| Tool | License | Note |
|------|---------|------|
| LibreSprite | GPL-2.0 | Permissive for game assets; shipped game doesn't need to disclose source |
| Tiled | GPL-2.0 or €39 commercial | Free for game assets; commercial license only if reselling Tiled itself |
| AudioCraft | MIT code + CC-BY-NC weights | **Non-commercial model weights**: research/jam only; switch to Stable Audio for shipped games |
| glslang | BSD 3-Clause | Clean; widely used in graphics toolchains |
| DXC | LLVM/permissive | Clean; Microsoft-maintained |

---

## 3D Generation Research (Verified)

**Status**: First pass complete. Stale/wrong items identified, new tools evaluated.

### CRITICAL EPIC FINDINGS (3D Gen)

**STALE / WRONG:**
1. **blender-mcp vs. mcp-for-blender** - PyPI renamed; epic text wrong
2. **Tripo "base" vague** - Current is H3.1 (Jan 2026), TripoSG is vaporware
3. **Community mcp-for-blender vs. Blender Lab MCP** - Official exists (5.1+)
4. **Unreal 5.8 experimental vs. 5.9 Preview** - 5.9 (Nov 2026) has production MCP
5. **TripoSR obsolete** - TRELLIS.2 and Hunyuan3D-2.1 are superior
6. **No mention of Hunyuan3D regional license risk** - Tencent community excludes EU/UK/SK

**NEW RECOMMENDED:**
1. **TRELLIS.2 (Microsoft, Dec 2024)** - MIT, 4B-param local PBR
2. **Hunyuan3D-2.1 (Tencent, Jun 2025)** - Apache-2.0 OR Tencent community
3. **ComfyUI 3D backend** - Native TRELLIS.2 + Hunyuan3D (Q2–Q3 2026)
4. **Meshy.ai auto-rigging** - Apr 2025 API; combined 3D + rig
5. **Blender Lab MCP** - Official (5.1+), alternative to community version


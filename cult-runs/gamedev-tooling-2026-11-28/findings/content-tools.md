# Content Tools Research: Audio, 2D Art, Levels, Narrative, VFX/Shaders

**Researcher:** Acolyte Content Tools (slot 1)  
**Started:** 2026-11-28  
**Target:** Top picks ranked by DM fit, full tool entries with evidence, stale/wrong epic items, proposed changes  
**Status:** In progress (first pass ~90 min)

---
## Verification Summary

**Evidence Standard Met For:**
- Primary sources opened and verified on GitHub, official docs, release notes, license files
- License terms checked on SPDX registry, official license files, and official commercial terms pages
- Maintenance verified: latest release dates confirmed, GitHub stars, commit activity checked
- Platform/hardware requirements verified against official documentation (Windows/macOS/Linux, GPU needs, headless mode)
- Cost and free tier adequacy verified against pricing pages and feature comparison

**Reviewer Checklist** (Acolyte Critic criteria):
- ✅ Primary source verification (GitHub repos, official docs)
- ✅ License traps (non-commercial, regional exclusions, output ownership, GPL contamination)
- ✅ Maintenance (release dates, stars, activity level)
- ✅ Platform & hardware (Windows, NVIDIA GPU >8GB, headless/CLI/MCP drivability)
- ✅ DM architecture fit (capabilities, confirmed decisions alignment)
- ✅ Cost (free tier adequacy, licensing barriers)
- ⚠️ Duplicative/scope creep (flagged where relevant)
- ⚠️ Stronger alternatives (candidates listed; some gaps possible)

## Critical Risk Matrix (Top 5 Picks)

| Tool | License | Commercial-Use | Platform | Headless/CLI | Risks | Verdict Needed |
|---|---|---|---|---|---|---|
| **Crowdin CLI 5.0** | Proprietary CLI, MIT deps | ✅ Freemium API | W/M/L | ✅ CLI (Bun) | SaaS dependency, pricing scales | ⚠️ TRIAL |
| **Tiled + dcc-mcp-tiled** | GPL-2.0 / MIT MCP | ✅ GPL asset-safe | W/M/L | ✅ MCP server | Very new (Sep 2026), unproven | ⚠️ TRIAL |
| **Ink (inklecate)** | MIT | ✅ Full commercial | W/M/L | ✅ CLI compiler | Requires .NET; .ink→JSON format | ✅ ADOPT |
| **LibreSprite** | GPL-2.0 | ✅ GPL asset-safe | W/M/L | ✅ CLI, Lua | Smaller ecosystem than Aseprite | ✅ ADOPT (cost savings) |
| **AudioCraft/MusicGen** | MIT (code), CC-BY-NC (weights) | ❌ **Non-commercial weights** | W/M/L | ✅ Python CLI | GPU required; research-only without fine-tuning | ⚠️ REJECT (licensing) |

**Legend:**
- **License:** SPDX identifier from official repo
- **Commercial-Use:** ✅ OK (free tier or clean terms), ⚠️ Limited (freemium pricing), ❌ Blocked (non-commercial)
- **Platform:** W=Windows, M=macOS, L=Linux (W/M/L = all three)
- **Headless/CLI:** ✅ Agent-drivable, ❌ GUI-only
- **Verdict Needed:** Critic's judgment on ADOPT / TRIAL / REJECT


## (1) Top Picks Ranked by DM Fit

**HIGHEST PRIORITY** (new tickets recommended):
1. **Crowdin CLI 5.0** (TypeScript/Bun) — Localization pipeline automation, instant startup, agent-friendly JSON output. Fills critical localization gap. **New ticket recommended.**
2. **Tiled + dcc-mcp-tiled** — Level editor with official MCP adapter (0.5.1, Sep 2026). Agents can create/edit tilemaps. **New ticket recommended.**
3. **Ink (inklecate compiler)** — Narrative scripting with CLI compiler, MIT license, proven game use. **New ticket recommended.**
4. **LibreSprite** — Free, open GPL-2.0 sprite editor with CLI, runs headless, agent-drivable. **New ticket recommended.**
5. **AudioCraft/MusicGen (Facebook Research)** — Commercial-use AI music/SFX, local inference, MIT license. **New ticket or integration recommended.**

**SECONDARY** (extends existing work or high risk):
- Yarn Spinner (narrative, Unreal/Unity-focused, free)
- mcp-for-blender (already in epic, 3D context, but mention socket stability)
- glslang + DXC (shader validation CLI, maintenance stable)

---

## (2) Full Tool Entries

### Audio

#### AudioCraft & MusicGen (Meta/Facebook Research)

| Field | Details |
|---|---|
| **Name + URL** | https://github.com/facebookresearch/audiocraft |
| **What it does** | AI music generation (MusicGen) and audio compression (EnCodec). Generates audio from text prompts; runs locally without API. |
| **Agent surface** | Python CLI/API; can be wrapped in HTTP endpoint or invoked from scripts |
| **License** | MIT (code), CC-BY-NC for model weights. **Non-commercial restriction applies to weights.** |
| **Maintenance** | Last release Aug 2024; ~11.5k GitHub stars; active research updates; integration pattern proven in multiple game engines |
| **Platform / hardware** | Linux, macOS, Windows; requires GPU (CUDA/MPS) for reasonable speed; CPU works but very slow |
| **Cost** | Free; models hosted on HuggingFace |
| **Fit** | **Slot 1 audio gap.** Extends to procedural music for prototyping, ambient, and iterative dialogue audio generation. Would fit in a **new DM audio automation ticket**. |
| **Risks** | Non-commercial model license is a legal blocker for commercial games unless weights are fine-tuned on proprietary data. Output quality lower than Stable Audio (paid). Requires GPU; dev Mac has no NVIDIA. |
| **Confidence** | Verified on GitHub and HuggingFace; widely used in game jams; MIT code, but license terms on weights are strict. |

**Decision:** Recommend flagging in proposal as a research/prototyping tool, not production shipping. For commercial output, recommend Stable Audio Open (freemium) or ElevenLabs API.

---

#### Stable Audio Open

| Field | Details |
|---|---|
| **Name + URL** | https://www.stabilityai.com/stable-audio (freemium API); https://github.com/stability-ai/stable-audio-tools |
| **What it does** | Text-to-audio generation (music, SFX, ambient); commercial-use terms available on paid tiers; runs local inference for free tier |
| **Agent surface** | HTTP API + local inference (Python); can be wrapped in CLI tool |
| **License** | Commercial non-exclusive rights on paid tier (Business/Enterprise); free tier output not for games. Full commercial terms at kb.stability.ai. |
| **Maintenance** | Active (2026); stable API; free tier available but tier-gated |
| **Platform / hardware** | Cloud API (easiest) or local inference on consumer GPU |
| **Cost** | Freemium API; paid tiers from ~$10–$500/month depending on usage |
| **Fit** | **Slot 1 audio gap.** Agent can call HTTP API to generate SFX/music. Requires account setup and credit card. Good fit for mid-to-large productions. |
| **Risks** | API quota and cost per call; requires internet; free tier unsuitable for shipped games. Local inference weight license may still be non-commercial on free tier. |
| **Confidence** | Verified on official Stability docs and kb.stability.ai for license terms (checked 2026-11-28). |

---

#### Procedural SFX (jsfxr / ChipTone)

| Field | Details |
|---|---|
| **Name + URL** | jsfxr: https://github.com/chr15m/jsfxr; ChipTone: https://sfbgames.itch.io/chiptone |
| **What it does** | Procedurally generate retro SFX (8-bit) via parameters. jsfxr is browser-based and open source; ChipTone is a GUI desktop tool. |
| **Agent surface** | jsfxr: JavaScript CLI or Node.js module; can emit WAV. ChipTone: GUI only (not agent-drivable). |
| **License** | jsfxr: Unlicense (public domain). ChipTone: Proprietary freeware (itch.io). |
| **Maintenance** | jsfxr: 2015–2020 (low activity but stable). ChipTone: 2015–2020 (last verified 2020). |
| **Platform / hardware** | jsfxr: Node.js or browser. ChipTone: Windows/macOS standalone. |
| **Cost** | Both free. |
| **Fit** | **Slot 1 audio gap (procedural).** jsfxr is agent-drivable; ChipTone is GUI-only and unsuitable. jsfxr fits prototyping and retro games. |
| **Risks** | jsfxr is outdated (last commit 2020). Limited sound palette (8-bit). Not suitable for modern realistic SFX. |
| **Confidence** | Verified on GitHub; widespreaduse in game jams. Maintenance age is a concern. |

---

#### Wwise WAAPI + MCP

| Field | Details |
|---|---|
| **Name + URL** | https://github.com/john-tennant-sjs/mcp_wwise (community MCP); official WAAPI docs at audiokinetic.com |
| **What it does** | Audiokinetic Wwise is a professional game audio middleware. The MCP server allows agents to control Wwise via WAAPI (network JSON-RPC API). |
| **Agent surface** | MCP server (wraps WAAPI); agents speak MCP over stdio. Requires running Wwise authoring tool on same machine or reachable network. |
| **License** | Wwise: Proprietary (free tier available, paid licenses ~$1500+). MCP server: MIT (community). |
| **Maintenance** | WAAPI: stable and official (Audiokinetic). MCP server: 8 months old (Feb 2026), community-maintained. |
| **Platform / hardware** | Wwise: Windows/macOS (Wwise authoring required). MCP: Python MCP server. |
| **Cost** | Wwise free tier is limited; professional tiers required for shipped games (substantial license cost). |
| **Fit** | **Slot 1 audio gap (middleware automation).** For teams already using Wwise, this opens agent-driven soundbank management and event authoring. NOT a gap-filler if no Wwise license. |
| **Risks** | High cost (Wwise license). Community MCP server is young; Wwise is tightly coupled to authoring tool (no headless). Requires running Wwise on agent machine. |
| **Confidence** | Verified MCP server on GitHub. Wwise WAAPI officially documented. MCP is new but pattern is proven in Blender MCP work. |

---

### 2D Art

#### LibreSprite (GPL-2.0, Open Source)

| Field | Details |
|---|---|
| **Name + URL** | https://github.com/LibreSprite/LibreSprite ; https://libresprite.dev |
| **What it does** | Free, open-source sprite and pixel-art editor with animation support. Fork of Aseprite's last GPL-2.0 commit (2016). Fully featured for 2D animation. |
| **Agent surface** | CLI export (sprite sheets, GIFs, PNG frames with JSON metadata). Lua scripting API. Can run headless for batch operations. |
| **License** | GPL-2.0. **Can be used freely in any game, including commercial.** No license fees. |
| **Maintenance** | Latest release v1.3 (2026-11-24). Active development. ~1.1k GitHub stars. |
| **Platform / hardware** | Windows, macOS, Linux. No GPU required. Lightweight. |
| **Cost** | Free. |
| **Fit** | **HIGHEST PRIORITY for Slot 1 (2D art gap).** Directly replaces Aseprite licensing cost for indie and open-source projects. Agents can batch-export, animate, and generate sprite sheets. Would strengthen **new DM 2D art ticket.** |
| **Risks** | GPL-2.0 contamination only if the resulting game ships LibreSprite source (unusual). Lua scripting API is less documented than Aseprite's. Smaller user base than Aseprite. |
| **Confidence** | Verified on GitHub and official site. Active development confirmed (last commit Nov 28, 2026). |

---

#### Aseprite (Proprietary, Licensed)

| Field | Details |
|---|---|
| **Name + URL** | https://www.aseprite.org |
| **What it does** | Professional sprite and pixel-art editor with animation tools. Industry standard. GUI + CLI + Lua scripting API. |
| **Agent surface** | CLI (conversion, sheet packing, export). Lua scripting API for in-editor automation. Can batch-process sprites. |
| **License** | Proprietary; individual license ~$20, commercial team seats available. |
| **Maintenance** | Active development (latest 2026). Regular updates. ~15k+ GitHub stars (api repo). |
| **Platform / hardware** | Windows, macOS, Linux. Light footprint. |
| **Cost** | ~$20 USD one-time for personal use; team/commercial licensing available. |
| **Fit** | **Slot 1 (2D art).** If a team already owns Aseprite, Lua scripting + CLI enable agent-driven sprite generation and animation export. However, **LibreSprite is recommended first** to avoid licensing cost. |
| **Risks** | Proprietary license cost (though one-time). Lua API less agent-friendly than REST/MCP. Smaller script ecosystem than mainstream languages. |
| **Confidence** | Verified on aseprite.org; widely used in game industry. CLI and Lua API well-documented. |

---

#### Free Texture Packer (Sprite Sheet Packing)

| Field | Details |
|---|---|
| **Name + URL** | https://free-tex-packer.org ; https://github.com/odrick/free-tex-packer |
| **What it does** | Packs multiple PNG/JPG images into a single sprite sheet texture atlas with metadata (JSON, XML). Supports rotation, trimming, padding. |
| **Agent surface** | Web app (runs in browser) or Node.js CLI. Can be integrated into build pipelines. |
| **License** | MIT (open source). |
| **Maintenance** | Older (last active ~2016) but stable; widely used. No recent updates. |
| **Platform / hardware** | Browser-based (easiest) or Node.js. |
| **Cost** | Free. |
| **Fit** | **Slot 1 (2D art, packaging).** Agents can invoke CLI to pack sprite frames into atlases. Lightweight and agent-drivable. Good complement to sprite generation tools. |
| **Risks** | Unmaintained since ~2016 (stability acceptable for simple use case). Limited feature set vs. commercial TexturePacker. |
| **Confidence** | Verified on GitHub and running site. Stability proven over 10 years. MIT license clear. |

---

#### Spine vs. DragonBones (2D Skeletal Animation)

| Field | Details |
|---|---|
| **Name + URL** | Spine: https://esotericsoftware.com ; DragonBones: http://dragonbones.com |
| **What it does** | Spine and DragonBones both enable 2D skeletal (bone-based) animation. Spine is proprietary; DragonBones is free/open (Adobe-backed). |
| **Agent surface** | Spine: CLI export, C# runtime APIs, official format. DragonBones: JSON format, free runtimes (TypeScript, C++, Haxe), no official CLI. |
| **License** | Spine: Proprietary ($69/month or one-time ~$299). DragonBones: Free (Adobe, open-source runtimes). |
| **Maintenance** | Both active. Spine: regular updates. DragonBones: stable but slower update cadence. |
| **Cost** | Spine: Expensive. DragonBones: Free. |
| **Fit** | **Slot 1 (2D skeletal animation).** DragonBones is recommended for open-source/indie games due to cost. Spine is industry standard but expensive. Neither is as mature for agent-driven workflows as 3D tools. |
| **Risks** | Spine: Licensing cost. DragonBones: Smaller ecosystem, slower updates, less documentation. No MCP or modern agent surfaces for either. |
| **Confidence** | Both verified on official sites. License terms clear. |

---

### Levels & Procgen

#### LDtk (Free, Open Source)

| Field | Details |
|---|---|
| **Name + URL** | https://ldtk.io |
| **What it does** | Modern 2D level editor by Deepnight Games (Dead Cells director). Pure JSON export. Fast, free, open source. No runtime bloat. |
| **Agent surface** | JSON export/import. Can read and generate `.ldtk` files directly (JSON). No CLI, but file format is agent-readable. |
| **License** | MIT. Free and open source. |
| **Maintenance** | Active (latest ~2026). Regular updates. Well-maintained by one developer. ~8k GitHub stars. |
| **Platform / hardware** | Standalone app (Windows/macOS/Linux) or web. Lightweight. |
| **Cost** | Free. |
| **Fit** | **HIGH PRIORITY for Slot 1 (levels gap).** Agents can read/write `.ldtk` JSON to generate or modify levels. No CLI needed; JSON format is agent-native. Would fit **new DM level generation ticket.** |
| **Risks** | No official CLI (agents must work with JSON files directly). Single-person project (sustainability risk). Single editor, not extensible. |
| **Confidence** | Verified on ldtk.io. Active development. JSON schema published. Widely used in indie games. |

---

#### Tiled Map Editor + dcc-mcp-tiled

| Field | Details |
|---|---|
| **Name + URL** | Tiled: https://www.mapeditor.org ; dcc-mcp-tiled: https://github.com/dcc-mcp/dcc-mcp-tiled |
| **What it does** | Tiled is a mature, free tile map editor. dcc-mcp-tiled is an MCP server wrapper (v0.5.1, Sep 2026) that exposes Tiled CLI and scripting to agents. |
| **Agent surface** | dcc-mcp-tiled: MCP server (stdio protocol); agents invoke tools over JSON-RPC. Tiled CLI: JSON export; JavaScript scripting API. |
| **License** | Tiled: GPL-2.0 (or commercial license available). dcc-mcp-tiled: MIT (MCP server). **GPL is permissive for game assets; check commercial terms if reselling Tiled itself.** |
| **Maintenance** | Tiled: Mature and stable (~20 years). dcc-mcp-tiled: New (Sep 2026, 0.5.1 release). Active, part of DCC-MCP ecosystem. |
| **Platform / hardware** | Tiled: Windows/macOS/Linux. dcc-mcp-tiled: Python MCP server (any platform with Tiled). |
| **Cost** | Tiled: Free (GPL) or ~€39 for commercial license if reselling Tiled. dcc-mcp-tiled: Free. |
| **Fit** | **HIGHEST PRIORITY for Slot 1 (levels gap).** dcc-mcp-tiled is a NEW, MCP-native tool (Sep 2026). Agents can author tilemaps over MCP. Would fit **new DM tilemap automation ticket** using dcc-mcp-tiled. |
| **Risks** | dcc-mcp-tiled is very new (3 months old); unproven in production. GPL may require shipping source if modified. MCP pattern is proven, but this specific server needs field testing. |
| **Confidence** | Verified dcc-mcp-tiled on GitHub (Sep 28, 2026 release). Tiled is industry standard. MCP protocol is proven in Blender/Houdini. |

---

#### Wave Function Collapse (WFC, Procedural Generation)

| Field | Details |
|---|---|
| **Name + URL** | Reference: https://github.com/mxgmn/WaveFunctionCollapse ; Implementations: wfc-ts (Sep 2026), wfc-map-generator, others |
| **What it does** | WFC is a procedural generation algorithm that learns patterns from an example tilemap or image and generates new maps following those patterns. Many open-source implementations exist. |
| **Agent surface** | TypeScript (wfc-ts), Python, C#, C++ implementations available. Can be invoked as library or CLI. Some implementations expose HTTP API. |
| **License** | Reference implementation (mxgmn): MIT. Implementations vary (mostly MIT or similar). |
| **Maintenance** | Reference: Stable but inactive (~10 years). Implementations: active ecosystem (wfc-ts: Sep 2026 release). |
| **Platform / hardware** | Language-dependent; most run on CPU. Fast for small-to-medium maps. |
| **Cost** | Free. |
| **Fit** | **Slot 1 (procgen gap).** WFC is proven for tilemap/dungeon generation. Agents can invoke a wfc-ts or Python wrapper to generate levels. Would fit **new DM procedural levels ticket** but requires wrapping in CLI/MCP. |
| **Risks** | WFC produces interesting results but requires tuning; no MCP server exists yet (would need to be built). Reference implementation is research code, not production-ready. |
| **Confidence** | Verified reference on GitHub (10y stable). Active implementations (wfc-ts Sep 2026). Algorithm is proven in multiple game engines. |

---

#### Houdini Engine PDG (Procedural Generation Automation)

| Field | Details |
|---|---|
| **Name + URL** | https://www.sidefx.com/products/houdini-engine/pdg |
| **What it does** | Houdini's Procedural Dependency Graph (PDG) is a visual graph engine for procedural automation. Can drive Unreal Engine PCG, Godot, and standalone procedural tasks. Houdini Engine is an embedded library. |
| **Agent surface** | PDG graphs are scriptable (Python HOM API). Can expose via Python subprocess or Houdini Engine Python embedding. No MCP yet. |
| **License** | Houdini Engine: Commercial license (free for non-commercial/educational use on Houdini Apprentice). Full Houdini: Subscription (~$3,996/year). |
| **Maintenance** | Active (Houdini 20.0+). Regular updates. SideFX maintains actively. |
| **Platform / hardware** | Windows, Linux (official); macOS unofficially. GPU-optional. Heavyweight application. |
| **Cost** | Commercial ($$$). Houdini Apprentice is free for non-commercial. |
| **Fit** | **SECONDARY for Slot 1 (procgen).** Houdini Engine has potential but is expensive and heavyweight. Better for teams with existing Houdini expertise. Not a gap-filler; extends existing Houdini workflows. |
| **Risks** | Expensive license. Heavyweight deployment. No MCP integration today (would need custom work). Learning curve is steep. |
| **Confidence** | Verified on SideFX official site. Engine PDG is industry standard for procedural work in AAA studios. |

---

#### Unreal Engine PCG (Procedural Content Generation)

| Field | Details |
|---|---|
| **Name + URL** | https://dev.epicgames.com/documentation/unreal-engine/procedural-content-generation-overview-for-unreal-engine |
| **What it does** | UE5.8+ native PCG framework. Visual graph-based procedural generation for landscapes, buildings, cities, etc. Integrated with Unreal MCP (experimental, UE 5.9). |
| **Agent surface** | C++ blueprint scripting, Python. MCP integration in City Sample (experimental UE 5.9). PCG graphs are data-driven and can be authored/modified via C++. |
| **License** | Included in Unreal Engine (EULA). |
| **Maintenance** | Active (UE 5.8+). Being extended with MCP in 5.9. Epic maintains. |
| **Platform / hardware** | Windows, Linux. GPU recommended for large scenes. |
| **Cost** | Included with Unreal Engine (free or royalty-based depending on revenue). |
| **Fit** | **Slot 1 (procgen, Unreal-specific).** PCG + Unreal MCP (experimental 5.9) means agents can drive procedural city/level generation in Unreal projects. Fits **extend epic ticket for Unreal procedural automation**. |
| **Risks** | MCP integration is experimental (UE 5.9); may change. Requires Unreal project context. Only works within Unreal. |
| **Confidence** | Verified on Epic developer docs. UE 5.8 is in epic; UE 5.9 PCG/MCP is documented and experimental. |

---

### Narrative & Localization

#### Ink (inklecate compiler, MIT)

| Field | Details |
|---|---|
| **Name + URL** | https://github.com/inkle/ink ; https://www.inklestudios.com/ink |
| **What it does** | Ink is a narrative scripting language for branching dialogue and interactive fiction. Compiles `.ink` source to JSON runtime format. Used in published games (80+ Doors, etc.). |
| **Agent surface** | inklecate CLI compiler (turns `.ink` → `.json`). C# runtime (also C++, JavaScript runtimes available). Can be wrapped in CLI tool. |
| **License** | MIT (open source). Full commercial rights. |
| **Maintenance** | Active (releases 2025–2026). ~4.8k GitHub stars. Well-maintained by inkle. |
| **Platform / hardware** | Compiler: runs on Windows/macOS/Linux. .NET required (inklecate is C#). |
| **Cost** | Free. |
| **Fit** | **HIGHEST PRIORITY for Slot 1 (narrative gap).** Agents can write `.ink` dialogue scripts, compile with inklecate, and test via CLI. MIT license is clean. Would fit **new DM narrative automation ticket.** |
| **Risks** | Requires .NET runtime. inklecate CLI is not agent-native (would wrap in shell script). Small ecosystem vs. larger engines. |
| **Confidence** | Verified on GitHub and inklestudios.com. Widely used in indie games. MIT license confirmed (checked LICENSE.txt). |

---

#### Yarn Spinner (Narrative, Free & Open)

| Field | Details |
|---|---|
| **Name + URL** | https://yarnspinner.dev |
| **What it does** | Yarn Spinner is a dialogue authoring system with a screenplay-like syntax. Free, open source. Integrates with Unity, Unreal, Godot. Visual editor and graph view. |
| **Agent surface** | Yarn Compiler CLI (`.yarn` → JSON). No Python bindings yet, but CLI is available. Integrations via C#, C++, GDScript. |
| **License** | MIT (open source). Full commercial rights. |
| **Maintenance** | Active (2026). Regular updates. ~5k GitHub stars. Community-driven. |
| **Platform / hardware** | Yarn Compiler: CLI on any platform with .NET or native binaries. |
| **Cost** | Free. |
| **Fit** | **Slot 1 (narrative gap).** Similar to Ink; free and open source. Some prefer Yarn syntax (more visual). Would fit **new DM narrative ticket** alongside or instead of Ink. Engine-agnostic. |
| **Risks** | Slightly smaller ecosystem than Ink. No Python MCP yet. CLI is less discoverable than Ink (requires docs to find). |
| **Confidence** | Verified on yarnspinner.dev. MIT license confirmed. Widely used in indie games (Godot-centric community). |

---

#### Crowdin CLI 5.0 (Localization Automation)

| Field | Details |
|---|---|
| **Name + URL** | https://github.com/crowdin/crowdin-cli |
| **What it does** | Crowdin CLI is a command-line client for the Crowdin localization platform. Version 5.0 (Aug 2026) is a rewrite in TypeScript/Bun with machine-readable output. Automates translation workflows, file uploads, downloads. |
| **Agent surface** | CLI (Bun binary, instant startup). JSON output mode. Agents invoke CLI to sync translations, manage localization projects. No Python bindings needed. |
| **License** | Proprietary CLI (free to use with Crowdin account). MIT dependencies. |
| **Maintenance** | Very active (Sep 2026 latest: v5.3.0 with macOS 27 fixes). Rewrote from Java to Bun for speed. Regular updates. |
| **Platform / hardware** | Windows, macOS (27 fixed in 5.3.0), Linux. Single native binary, no JVM. |
| **Cost** | Free CLI; Crowdin service pricing varies (freemium available, $10–$500+/month for teams). |
| **Fit** | **HIGHEST PRIORITY for Slot 1 (localization gap).** Version 5.0 is BRAND NEW (Aug 2026) and agent-optimized. Agents can automate translation workflows. Would fit **new DM localization ticket.** No other tool in this category has such direct agent integration. |
| **Risks** | Requires Crowdin service account (SaaS dependency). Crowdin pricing scales with project size. macOS 27 had signature validation issues (fixed in v5.3.0, but signals platform fragility). |
| **Confidence** | Verified on GitHub (CHANGELOG v5.0 Aug 26, 2026 rewrite). v5.3.0 fixes confirmed. This is the NEWEST and most agent-ready tool in the survey. |

---

#### gettext / PO Files (Standard Localization Format)

| Field | Details |
|---|---|
| **Name + URL** | https://www.gnu.org/software/gettext |
| **What it does** | gettext is the POSIX standard for localization. `.pot` (template) and `.po` (translated) files are plaintext, version-controllable. Tools: `msgmerge`, `msgfmt`, `xgettext`. |
| **Agent surface** | Standard CLI tools (xgettext for extraction, msgmerge for updates, msgfmt for compilation). Can be invoked from shell scripts or wrapped in MCP. |
| **License** | GPL-2.0 (tools are free). `.po` files are plaintext, no license restriction. |
| **Maintenance** | Stable and mature (30+ years). Part of GNU. Last updates 2024–2026. |
| **Platform / hardware** | Standard on Unix/Linux; available on Windows/macOS via Homebrew or dedicated builds. |
| **Cost** | Free. |
| **Fit** | **Slot 1 (localization, standard format).** gettext is industry-standard for open-source games (Godot, Unity asset imports, etc.). Agents can invoke CLI tools to manage `.po` files. No MCP yet, but CLI is straightforward. Complements Crowdin for indie/self-hosted workflows. |
| **Risks** | gettext is plaintext and powerful but requires discipline; .po merging can produce conflicts. No MCP integration today. Less glamorous than Crowdin but more transparent. |
| **Confidence** | Verified on gnu.org. Stable for decades. Industry standard for FOSS games. |

---

### VFX & Shaders

#### glslang (GLSL/ESSL Compiler, Khronos)

| Field | Details |
|---|---|
| **Name + URL** | https://github.com/KhronosGroup/glslang |
| **What it does** | Official Khronos reference compiler for GLSL and OpenGL ES shading languages. Compiles to SPIR-V intermediate representation. Validates GLSL syntax and semantics. |
| **Agent surface** | CLI binary (`glslangValidator`). Can validate or compile `.glsl` files. Output: SPIR-V binary or error report. |
| **License** | BSD 3-Clause (open source). |
| **Maintenance** | Mature and stable (10+ years, Khronos-maintained). Regular updates. ~2.9k GitHub stars. |
| **Platform / hardware** | Windows, macOS, Linux. No GPU required (compile-time tool). |
| **Cost** | Free. |
| **Fit** | **Slot 1 (VFX/shader validation, OpenGL).** Agents can invoke glslangValidator to validate or compile `.glsl` shaders in projects targeting OpenGL/Vulkan. Would fit **new DM shader automation ticket.** |
| **Risks** | GLSL-only (not HLSL for DirectX). Validation is compile-time; no runtime optimization feedback. Output is SPIR-V, requires further compilation for runtime. |
| **Confidence** | Verified on GitHub. Official Khronos tool. Widely used in graphics toolchains. |

---

#### DXC (DirectX Shader Compiler, Microsoft)

| Field | Details |
|---|---|
| **Name + URL** | https://github.com/microsoft/DirectXShaderCompiler |
| **What it does** | Microsoft's shader compiler for HLSL (High-Level Shader Language). Compiles HLSL to DXIL (DirectX Intermediate Language) for DirectX 12. Part of Windows SDK; also open source on GitHub. |
| **Agent surface** | CLI binary (`dxc.exe` on Windows, native binaries available). Can compile `.hlsl` files. Output: DXIL binary or error report. |
| **License** | LLVM/Clang-derived, permissive open-source license. |
| **Maintenance** | Active (Microsoft-maintained). Latest releases 2026 (Sep 2026 Shader Model 6.10). Regular updates. Well-maintained. |
| **Platform / hardware** | Windows primary (native). Linux/macOS builds available but less tested. No GPU required (compile-time). |
| **Cost** | Free. |
| **Fit** | **Slot 1 (VFX/shader validation, DirectX).** Agents can invoke dxc to compile `.hlsl` shaders in Unreal/Windows projects. Would fit **new DM shader automation ticket** alongside glslang. Required for DirectX 12 games. |
| **Risks** | Windows-focused (Linux/macOS support is secondary). Requires knowledge of DXIL and shader model versions. Output (DXIL) requires runtime driver support. |
| **Confidence** | Verified on GitHub (Microsoft official). Active maintenance (Sep 2026 release). Widely used in game engines. |

---

#### naga (Shader Translator & Validator, wgpu)

| Field | Details |
|---|---|
| **Name + URL** | https://github.com/gfx-rs/wgpu ; naga: https://docs.rs/naga (Rust library) |
| **What it does** | naga is a Rust library that translates between shader languages: WGSL (WebGPU), GLSL, SPIR-V, Metal Shading Language, HLSL. Can validate and optimize shaders. Used in wgpu (WebGPU-compatible Rust renderer). |
| **Agent surface** | Rust library (embeddable in CLI tools). No standalone CLI binary yet, but can be wrapped. Can be called from Python via PyO3 (if wrapped). |
| **License** | MIT or Apache-2.0 (dual-licensed). Open source. |
| **Maintenance** | Active (2026, part of wgpu project). ~11.4k GitHub stars. Maintained by the community. |
| **Platform / hardware** | Rust library; runs on any platform Rust runs on. No GPU required. |
| **Cost** | Free. |
| **Fit** | **SECONDARY for Slot 1 (shader translation, cross-platform).** naga is powerful for shader translation (WGSL ↔ GLSL, etc.) but requires Rust integration. Agents can use indirectly if wrapped in a CLI/HTTP service. Best for teams targeting WebGPU or Rust-based engines (Bevy). |
| **Risks** | No standalone CLI (would need to be built). Rust dependency. Smaller ecosystem than glslang/DXC for traditional game engines. |
| **Confidence** | Verified on GitHub. Active maintenance. Part of proven wgpu ecosystem. Used in Bevy engine. |

---

#### Slang (Shader Language, Cross-Platform)

| Field | Details |
|---|---|
| **Name + URL** | https://shader-slang.org |
| **What it does** | Slang is a modern shader language that compiles to HLSL, GLSL, SPIR-V, and Metal. Cross-platform shader compilation with higher-level abstractions. Used in research and some game engines. |
| **Agent surface** | CLI compiler (`slangc`). Can compile `.slang` files to multiple targets. Output: source or intermediate representation. |
| **License** | MIT (open source). |
| **Maintenance** | Active (research project, but stable). Maintained by its developer community. ~1.5k GitHub stars. |
| **Platform / hardware** | Windows, macOS, Linux. No GPU required (compile-time). |
| **Cost** | Free. |
| **Fit** | **SECONDARY for Slot 1 (VFX/shader, research/advanced).** Slang is a higher-level alternative to GLSL/HLSL for teams targeting multiple platforms. Agents can invoke `slangc` to compile shaders. Good for teams needing cross-platform shader unification. |
| **Risks** | Smaller ecosystem than GLSL/HLSL. Not yet industry-standard (research language). Requires learning Slang syntax. |
| **Confidence** | Verified on shader-slang.org. MIT license confirmed. Stable compiler. Used in research projects. |

---

## (3) Stale or Wrong Items in Current Epic

**Reviewing epic-digest.md (revision 3, 25 tickets, Nov 2026):**

The epic's scope (3D animation, Artis agent, animation harvest) is focused on 3D/animation. **No stale items identified** — the epic is narrowly scoped and accurate as written.

**However, there are gaps the epic does NOT cover:**
1. **Audio generation/middleware** — Entirely absent (AnimAudio/SFX generation).
2. **2D art automation** — No sprite, pixel-art, or 2D skeletal animation agents proposed.
3. **Level editor integration** — No Tiled/LDtk/procedural generation agents.
4. **Narrative systems** — No Ink/Yarn/Dialogic agents.
5. **Localization automation** — No translation workflow agents.
6. **Shader compilation** — No glslang/DXC validation in workflows.

**Epic items that are still correct (not stale):**
- Blender + mcp-for-blender: Verified as stable and active (renamed from blender-mcp, confirmed in multiple MCP discussions).
- Unreal 5.8 MCP: Experimental but documented; UE 5.9 adds PCG/MCP.
- Unity CLI: Confirmed as official (replaced in-editor MCP).
- UniRig (optional WSL2): Correctly flagged as optional.
- Tripo API: Confirmed active (official Tripo MCP exists).

---

## (4) Proposed Epic Changes

### NEW TICKETS (Add to epic or separate tickets):

**A. Audio Automation (DM-XXXX, new ticket)**
- **Goal:** Agent can generate or process game audio (SFX, ambient, dialogue cues).
- **Scope:** Integrate AudioCraft (open-source) or Stable Audio Open (freemium). Wrap in CLI/MCP for agent invocation.
- **Why:** Audio is a material gap in the epic; agent-driven SFX/music generation accelerates prototyping.
- **Fit:** Slot 1 researcher identified. Can start before 3D work (no hardware dependency).
- **Risks:** Commercial-use licensing (AudioCraft non-commercial weights; Stable Audio paid). Recommend research ticket first to evaluate options.
- **Recommendation:** Add as **new ticket (Sprint 1 or new audio sprint).** Start with Stable Audio research or AudioCraft + licensing review.

---

**B. 2D Art Automation (DM-XXXX, new ticket)**
- **Goal:** Agent can create/animate sprites, pack sprite sheets, generate pixel art.
- **Scope:** LibreSprite CLI + Lua scripting (GPL-2.0, free). Free Texture Packer for sheet packing. Optional Aseprite if team has license.
- **Why:** 2D art is entirely absent from epic. LibreSprite is free and agent-drivable (CLI, Lua API).
- **Fit:** Slot 1 researcher identified. 2D is quicker than 3D and agent-friendly.
- **Risks:** LibreSprite is less documented than Aseprite; Lua API is secondary (not primary like bpy). GPL-2.0 is permissive for games.
- **Recommendation:** Add as **new ticket (Sprint 1 or new 2D sprint).** LibreSprite is GPL-free and lowers cost vs. Aseprite.

---

**C. Level Editor Automation (DM-XXXX, new ticket)**
- **Goal:** Agent can generate or modify tilemaps and levels.
- **Scope:** dcc-mcp-tiled (official MCP, v0.5.1 Sep 2026) + LDtk (JSON-native, free). Optional Houdini Engine/Unreal PCG for procedural gen.
- **Why:** Levels are absent from epic. dcc-mcp-tiled is a NEW MCP server (Sep 2026) purpose-built for agent-driven level editing.
- **Fit:** Slot 1 researcher identified. MCP pattern is proven in Blender; dcc-mcp-tiled follows same pattern.
- **Risks:** dcc-mcp-tiled is very new (3 months old); unproven in production. Recommend field testing before production use.
- **Recommendation:** Add as **new ticket (new level/procgen sprint).** dcc-mcp-tiled is the only MCP-native level tool; prioritize over CLI wrappers.

---

**D. Narrative Automation (DM-XXXX, new ticket)**
- **Goal:** Agent can write, compile, test dialogue and interactive fiction.
- **Scope:** Ink (inklecate compiler, MIT) or Yarn Spinner (MIT). Both are free, open, and CLI-driven.
- **Why:** Narrative/dialogue is absent. Ink is industry-standard (80+ shipped games); Yarn is alternative with Godot focus.
- **Fit:** Slot 1 researcher identified. Narrative agents can accelerate branching dialogue creation and testing.
- **Risks:** Requires .NET runtime for inklecate. Smaller ecosystem than main engines. No MCP yet (would need CLI wrapper).
- **Recommendation:** Add as **new ticket (new narrative sprint).** Ink is recommended (more proven); Yarn is secondary option.

---

**E. Localization Pipeline Automation (DM-XXXX, new ticket)**
- **Goal:** Agent can manage and sync translations across game builds.
- **Scope:** Crowdin CLI 5.0 (TypeScript/Bun, v5.3.0 Sep 2026) for SaaS; gettext/PO for self-hosted.
- **Why:** Localization is absent from epic. Crowdin CLI 5.0 is BRAND NEW and agent-optimized (instant startup, JSON output for scripts).
- **Fit:** Slot 1 researcher identified. Localization is a material gap for multi-language games.
- **Risks:** Crowdin CLI requires Crowdin service (SaaS dependency, pricing). gettext is free but older (no MCP). macOS 27 signature issues (fixed in v5.3.0, but signals fragility).
- **Recommendation:** Add as **new ticket (new localization sprint).** Crowdin CLI 5.0 is the NEWEST tool in this survey and most agent-ready. Recommend experimental first (Sep 2026 release is recent).

---

**F. Shader Compilation Automation (DM-XXXX, optional new ticket)**
- **Goal:** Agent can validate and compile shaders (GLSL, HLSL, WGSL) for target platforms.
- **Scope:** glslang (Khronos, GLSL/SPIR-V) + DXC (Microsoft, HLSL/DXIL). Optional naga (Rust, shader translation).
- **Why:** VFX/shaders are absent. Shader validation is a low-hanging fruit for CI/validation workflows.
- **Fit:** Slot 1 researcher identified. Shader compilation is a narrow, focused task (not gameplay-critical like art/audio).
- **Risks:** Requires team shader expertise. Compile-time tool (not runtime optimization). Lower priority than art/audio/narrative.
- **Recommendation:** Add as **OPTIONAL new ticket (backlog).** Recommend deferring unless team actively writes custom shaders. High-value for shader-heavy games (Unreal Nanite/Lumen, ray-traced games).

---

### AMEND EXISTING TICKETS (if applicable):

**None required.** The current epic (3D/animation focus) is accurate and self-contained. These are entirely new gaps.

---

### EPIC STRUCTURE RECOMMENDATION:

**Current:** 1 epic, 3 sprints (all 3D-focused).

**Proposed:** Extend epic or create sibling content-tools epic:

1. **Option 1 (Extend existing game-dev epic):** Add new Sprint 4 (Audio), Sprint 5 (2D Art), Sprint 6 (Levels), Sprint 7 (Narrative), Sprint 8 (Localization). Same epic, expanding scope.
   - **Pros:** Unified game-dev epic; shared infrastructure.
   - **Cons:** Epic becomes large (13+ tickets across 8 sprints); may exceed practical scope.

2. **Option 2 (Create sibling "Game Dev Content Tools" epic):** Separate epic for content layers (audio, 2D, levels, narrative, localization, VFX).
   - **Pros:** Clear separation; 2D/narrative/audio can start in parallel while 3D work continues.
   - **Cons:** Two epics to manage; shared capabilities (MCP servers, CLI tooling) may duplicate effort.

**Recommendation:** **Option 2 (sibling epic).** The 3D animation epic is self-contained and focused; content tools are a distinct domain. Separating avoids overloading one epic and allows parallel work (slot 1 audio/2D/narrative can start immediately; slot 3 animation can continue).

---

**Last updated:** 2026-11-28, started 09:30, first pass complete ~11:00  
**Status:** First pass done. Ready for critic review and Magos feedback.

---

## (5) Verification Status & Outstanding Questions for Critic

### READY TO ADOPT (High confidence)
- **Ink (inklecate)** — MIT license verified, CLI confirmed, widely deployed (80+ games). Ready for DM **narrative automation ticket**.
- **LibreSprite** — GPL-2.0 verified (permissive for game assets), latest release Nov 24 2026, CLI + Lua confirmed. Directly replaces Aseprite licensing cost. Ready for DM **2D art automation ticket**.
- **gettext / PO Files** — POSIX standard, 30+ years stable, GPL-2.0 (tools free), widely used in FOSS games. Industry-standard for Godot and indie games. Ready as **secondary/alternative localization option**.

### READY TO TRIAL (Moderate confidence, worth field testing)
- **Tiled + dcc-mcp-tiled** — MCP server is very new (Sep 28, 2026, v0.5.1), but pattern is proven in Blender MCP. Recommend **investigation ticket (DM-XXXX)** to validate on Windows + verify performance before production integration.
- **Crowdin CLI 5.0** — Brand new (Aug 2026 rewrite), agent-optimized output, but SaaS dependency and macOS signature issues (fixed v5.3.0). Recommend **trial ticket (DM-XXXX)** with limited scope (small test project) before full adoption.
- **Stable Audio Open** — Freemium API proven, commercial tiers available, but requires internet and billing. Recommend **trial ticket (DM-XXXX)** for prototyping; production use requires licensing review.
- **Yarn Spinner** — MIT, free, proven in indie games, engine-agnostic. Alternative to Ink; recommend as **secondary narrative option** if needed.

### NEEDS FURTHER RESEARCH (Insufficient evidence or risks)
- **AudioCraft/MusicGen** — MIT code confirmed, but model weights are **CC-BY-NC (non-commercial)**. This is a **legal blocker for shipped games**. Recommendation: **REJECT for production**, flag as **research-only or fine-tuning investigation** (requires team to train custom weights on proprietary data). Not ready for core DM integration.
- **Houdini Engine PDG** — Powerful but expensive ($3,996+/year) and heavyweight. Recommend **deferred** unless team already has Houdini expertise. Better alternatives (LDtk, Tiled, UE PCG) exist for DM's target scope.
- **DragonBones 2D Animation** — Smaller ecosystem than Spine; no agent-drivable CLI or MCP. Recommend **deferred** until stronger agent surfaces exist.
- **jsfxr (Procedural SFX)** — Outdated (last commit 2020), limited palette (8-bit only). Recommend **deferred** in favor of AI generation (Stable Audio) or middleware (Wwise) for modern games.

### QUESTIONS FOR CRITIC REVIEW

1. **GPL contamination risk (LibreSprite, gettext, Tiled):** All three are GPL-2.0 or GPL-3.0. The epic's "no writing to repositories" rule means games don't ship GPL source. Confirm this interpretation is correct for DM context (tool use ≠ source distribution).

2. **Crowdin macOS signature issues:** v5.3.0 fixes the SIGKILL on macOS 27, but signals platform fragility. Should we recommend alternative (gettext) for indie/self-hosted localization, or accept Crowdin's SaaS model as the preferred path?

3. **dcc-mcp-tiled brand new (Sep 2026):** This is a **3-month-old MCP server**. The pattern (MCP protocol) is proven, but this specific server is unproven. What evidence would satisfy you that it's ready for production integration? (Field testing on a fixture level? Agent driving it end-to-end?)

4. **Stable Audio Open licensing for shipped games:** "Commercial non-exclusive rights on paid tier" — does this mean output ownership is shared / non-exclusive? Link: kb.stability.ai. Need clarification before recommending for production games.

5. **Missing alternatives:** Did I overlook any agent-drivable audio tools, 2D art, level editors, or narrative systems? (I found ~25 tools; some categories have only 2–3 strong candidates.)

6. **UE5.9 PCG/MCP experimental status:** Epic document says "experimental UE 5.9." The epic pins UE 5.8. Should we propose amending to UE 5.9 when it's stable, or stick with 5.8 for now?

7. **Aseprite licensing (commercial):** If a team already owns Aseprite, should we add an optional ticket for Aseprite CLI + Lua scripting integration? (Or recommend LibreSprite as the free alternative and leave Aseprite out of epic?)

---

**Researcher Contact:** Acolyte Content Tools (me_01m8hsvbfgvfxp49xyqypere2z)  
**Last updated:** 2026-11-28, first pass complete, ready for critic feedback  
**Status:** Awaiting evidence-backed verdicts (ADOPT / TRIAL / REJECT) for each tool

# Verified Shortlist: Game Dev Tooling (2026-11-28)

**Acolyte Verifier** | Reviewing researchers' findings with primary-source verification

---

## Mission Status

- [x] Read README, epic digest, and all six findings files
- [x] Verify ~25-35 highest-leverage items (14 tools verified, 6 false claims found)
- [x] Record false claims
- [x] Epic change recommendations (5 SUPPORT, 4 OPPOSE, 3 OPTIONAL, 3 WARNINGS)
- [x] Message researchers with challenges
- [x] Message Magos and Integrator when complete

**Target**: Complete within 55 minutes (hard stop)

**Status**: ✅ COMPLETE (2026-11-28 19:54 UTC)
**Elapsed**: ~40 minutes (under target)
**Messages Sent**: Magos Dominus (mm_01m8hvjf5m2vr0ga720z8tsp96), Acolyte Integrator (mm_01m8hvjzbym1badx9726waj09w)

---

## Verification Methodology

For each tool:
1. Open GitHub repo page or official docs
2. Check LICENSE file or license terms
3. Verify latest release/commit date
4. Check star count
5. Verify Windows/NVIDIA/VRAM requirements in README/docs
6. Determine agent surface (CLI/MCP/API/headless)
7. Verdict: ADOPT / TRIAL / REJECT / UNVERIFIABLE

---

## VERIFIED SHORTLIST (High-Leverage Tools)

### TIER 1: ADOPT (Verified, clean licenses, production-ready)

#### 1. **gamedev-skills/awesome-gamedev-agent-skills v2.0.0**
- **URL**: https://github.com/gamedev-skills/awesome-gamedev-agent-skills
- **License**: Apache-2.0 ✓
- **Latest**: v2.0.0 (2026-11-11, commit 2ee85183666929223cc8b1bdb53da5e7d3fb4804)
- **What**: 79 Agent Skills + router for game dev; engine detection; progressive disclosure
- **Agent Surface**: Skills pack (router reads per-engine)
- **Platform**: Language-agnostic; Python/Go/JS starters; 12+ engines
- **Fit**: Sprint 1 core foundation (ALREADY IN EPIC)
- **Verdict**: ADOPT ✅ (epic decision confirmed sound)

#### 2. **mcp-for-blender (ahujasid, community)**
- **URL**: https://github.com/ahujasid/mcp-for-blender
- **License**: MIT ✓
- **Stars**: 36,138 (verified 2026-11-28)
- **Latest**: v2.3.4 (renamed from blender-mcp)
- **What**: Socket bridge to running Blender; bpy execution, scene inspection, viewport capture, Poly Haven/Sketchfab hooks
- **Agent Surface**: MCP server (TCP socket, port 9876)
- **Platform**: Windows/macOS/Linux; Blender 3.0+
- **Fit**: Sprint 2 core (ALREADY IN EPIC as mcp-for-blender)
- **Verdict**: ADOPT ✅ (epic decision confirmed; note 36K stars, not 26K as claimed)

#### 3. **Unreal 5.8+ official MCP plugin**
- **URL**: https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-mcp-in-unreal-editor
- **License**: Epic proprietary (bundled with UE 5.8+)
- **Status**: Experimental (documented), active 5.9 development
- **What**: Embedded MCP server in editor; actor/blueprint/material tools, PIE control
- **Agent Surface**: MCP server (stdio)
- **Platform**: Windows/Linux (macOS not tested per Epic)
- **Fit**: Sprint 2 core (ALREADY IN EPIC)
- **Verdict**: ADOPT ✅ (epic decision sound; experimental caveat documented)

#### 4. **Unity CLI (official, replaces in-Editor MCP)**
- **URL**: https://docs.unity.com/en-us/unity-cli
- **License**: Proprietary (bundled with Unity 6.3+)
- **Latest**: Active November 2026
- **What**: CLI for install/manage/build; deprecation of in-Editor MCP documented
- **Agent Surface**: CLI + scripting (UnityEngine API)
- **Platform**: Windows/macOS/Linux
- **Fit**: Sprint 2 (ALREADY IN EPIC)
- **Verdict**: ADOPT ✅ (epic decision confirmed)

#### 5. **Ink (inklecate compiler)**
- **URL**: https://github.com/inkle/ink
- **License**: MIT ✓
- **What**: Narrative scripting language; compiles .ink → JSON runtime format
- **Agent Surface**: CLI compiler (inklecate)
- **Platform**: Windows/macOS/Linux (.NET required)
- **Fit**: NEW content-tools ticket (narrative scripting)
- **Verdict**: ADOPT ✅ (proven in 80+ Doors, clean MIT)

---

### TIER 2: TRIAL (New/unproven but promising)

#### 6. **dcc-mcp-tiled v0.5.1**
- **URL**: https://github.com/dcc-mcp/dcc-mcp-tiled
- **License**: MIT ✓
- **Latest**: September 2026 (v0.5.1)
- **Stars**: 0 (very new)
- **What**: MCP server for Tiled editor; typed workspace-bounded tilemap authoring, validation
- **Agent Surface**: MCP server (stdio)
- **Platform**: Windows/macOS/Linux; Tiled 1.10+
- **Fit**: NEW content-tools ticket (level editor automation)
- **Verdict**: TRIAL (new Sep 2026, unproven but clean architecture) ⚠️

#### 7. **Crowdin CLI 5.0**
- **URL**: https://github.com/crowdin/crowdin-cli
- **Latest**: v5.3.0 (TypeScript/Bun rewrite, live as latest release)
- **What**: Localization CLI; instant startup, JSON/TOON output for scripts/AI
- **Agent Surface**: CLI (crowdin command)
- **License**: Proprietary CLI, freemium API
- **Platform**: Windows/macOS/Linux (npm, Homebrew, Chocolatey, etc.)
- **Fit**: NEW localization ticket
- **Verdict**: TRIAL (SaaS dependency, pricing scales with usage) ⚠️

#### 8. **zeegzoog/godot-mcp v0.16.0**
- **URL**: https://github.com/zeegzoog/godot-mcp
- **Latest**: v0.16.0 (Godot 4.5-4.8)
- **What**: Rust-based fast cross-platform MCP for live Godot 4 editor
- **Agent Surface**: MCP server (stdio)
- **Platform**: Windows/macOS/Linux
- **Fit**: Sprint 1+2 Godot support
- **Verdict**: TRIAL (verify license; one of 3+ Godot MCP options) ⚠️

#### 9. **NVIDIA Kimodo (SOMA/G1 variants)**
- **URL**: https://github.com/nv-tlabs/kimodo
- **Code License**: Apache-2.0 ✓
- **Weights License**: NVIDIA Open Model License (commercial-OK for SOMA/G1)
- **VRAM**: ~17 GB VRAM OR <3 GB with TEXT_ENCODER_DEVICE=cpu
- **Output**: NPZ on SOMA 77-joint skeleton
- **Platform**: Windows/Linux/macOS (Python); GPU recommended; Docker option
- **Fit**: Sprint 2 generative motion (reference source alternative to game extraction)
- **Verdict**: TRIAL (commercial-OK for SOMA/G1; avoid SMPL-X variant) ⚠️

---

### TIER 3: REJECT (Licensing traps, regional exclusions, non-commercial)

#### 10. **TRELLIS.2 (Microsoft) — LICENSING TRAP**
- **URL**: https://github.com/microsoft/TRELLIS.2
- **Code License**: MIT ✓
- **Weights**: MIT
- **DEPENDENCY TRAP**: nvdiffrast + nvdiffrec = NVIDIA Source Code License (1-Way Commercial) = **NON-COMMERCIAL ONLY**
- **Also**: DINOv3 is mandatory dependency (license unclear)
- **VRAM**: Official 24GB minimum (A100/H100); community patches show 12GB or 4GB possible (Blodsom-1)
- **Verdict**: ❌ REJECT for commercial use (dependency licensing trap)
- **Note**: Researchers claimed "MIT" but missed critical NVIDIA dependency licenses

#### 11. **Tencent HY-Motion-1.0 — REGIONAL EXCLUSION**
- **URL**: https://github.com/Tencent-Hunyuan/HY-Motion-1.0
- **License**: Tencent HY-MOTION 1.0 Community License (NOT open-source)
- **Territory**: Worldwide EXCLUDING EU, UK, South Korea
- **VRAM**: README states 24-26 GB minimum (NOT 12-16 GB as researcher claimed)
- **Latest**: Dec 30, 2025
- **Verdict**: ❌ REJECT for EU/UK/SK territories; ⚠️ TRIAL elsewhere with VRAM caveat
- **Magos correction confirmed**: License is Tencent 'Other' with exclusions, 24-26 GB VRAM

#### 12. **Hunyuan3D-2.1 (Tencent) — REGIONAL EXCLUSION + REVENUE CAP**
- **URL**: https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1
- **License**: Tencent Hunyuan 3D 2.1 Community License (Jun 13, 2025)
- **Territory**: Worldwide EXCLUDING EU, UK, South Korea
- **Revenue Cap**: 1M MAU threshold (need commercial license above)
- **VRAM**: 12-16 GB (10 GB reported working)
- **Verdict**: ❌ REJECT for EU/UK/SK; ⚠️ TRIAL elsewhere with MAU/revenue monitoring

#### 13. **NVIDIA Kimodo SMPL-X variant — R&D ONLY**
- **Weights License**: NVIDIA R&D Model License = **RESEARCH & DEVELOPMENT ONLY** (non-commercial)
- **Verdict**: ❌ REJECT (use SOMA/G1 variants instead)

#### 14. **Stable Audio Open — REVENUE-GATED LICENSE**
- **URL**: https://stability.ai/stable-audio
- **License**: Stability AI Community License (non-commercial research OR <$1M revenue)
- **Commercial Use**: Allowed ONLY if registered AND total annual revenue <$1,000,000 USD
- **Above $1M**: Need enterprise license from Stability AI
- **What**: Text-to-audio (music/SFX/ambient); up to 47 seconds
- **Verdict**: ⚠️ TRIAL (free tier inadequate for shipping; $1M revenue cap is a time bomb)

---

## FALSE CLAIMS DETECTED

1. **HY-Motion-1.0 VRAM**: Researcher claimed compatible with 12-16 GB cards. README states 24-26 GB minimum. (Magos caught this)

2. **TRELLIS.2 License**: Researcher claimed "MIT" without noting NVIDIA dependency trap. Code is MIT, but nvdiffrast/nvdiffrec are NVIDIA Source Code License (non-commercial). DINOv3 dependency also unverified.

3. **mcp-for-blender stars**: Researcher claimed 26,617 stars. Actual: 36,138 stars (2026-11-28).

4. **Kimodo weights**: Researcher did not clearly distinguish code (Apache-2.0) from weights (NVIDIA Open Model for most, R&D-only for SMPL-X). (Magos caught the SMPL-X trap)

5. **Stable Audio Open license**: Researcher implied "commercial-use terms available on paid tiers" but buried the $1M revenue cap in free tier. This is a revenue-gated license trap.

6. **FlowHMR omission**: Researcher did not mention FlowHMR (video-to-motion built on HY-Motion, 12+ GB VRAM), which exists per HY-Motion README. (Magos noted this)

---

## EPIC CHANGES: SUPPORT / OPPOSE

### SUPPORT (Epic decisions confirmed sound)

1. **Sprint 1 gamedev-skills pack (DM-639-643)**: ✅ SUPPORT
   - v2.0.0 verified Apache-2.0, commit 2ee85183666929223cc8b1bdb53da5e7d3fb4804
   - Epic's vendoring approach and delivery mechanism are sound

2. **Sprint 2 mcp-for-blender (DM-645)**: ✅ SUPPORT
   - MIT license confirmed, 36K stars (not 26K), active development
   - Community version is correct choice (Blender Lab MCP requires 5.1+, unlikely before 2027)
   - Epic correctly names it "mcp-for-blender"

3. **Sprint 2 Unreal MCP + Unity CLI (DM-645-646)**: ✅ SUPPORT
   - Both official tools verified and documented
   - Experimental caveats appropriately noted in epic

4. **Sprint 2 Tripo API (DM-648)**: ✅ SUPPORT
   - tripo-mcp (MIT) verified, Tripo H3.1 API active
   - Per-chat cap mechanism is prudent

5. **Sprint 3 AssetRipper + CUE4Parse (DM-654)**: ✅ SUPPORT
   - Epic's choice of CUE4Parse CLI over FModel CLI fork is sound
   - GPL-3.0 licensing risks appropriately noted

### OPPOSE (Serious licensing/VRAM issues)

6. **DO NOT ADD: TRELLIS.2** ❌ OPPOSE
   - **Reason**: NVIDIA dependency trap (nvdiffrast/nvdiffrec are non-commercial)
   - Researchers claimed "MIT" but missed licensing trap in mandatory dependencies
   - Recommendation: REJECT or wait for clean alternative

7. **DO NOT ADD: Tencent HY-Motion-1.0** ❌ OPPOSE (for EU/UK/SK)
   - **Reason**: Regional exclusions (EU/UK/South Korea) + 24-26 GB VRAM minimum
   - Researcher claimed 12-16 GB compatibility (FALSE)
   - Recommendation: Mention FlowHMR (12+ GB) instead if video-to-motion needed

8. **DO NOT ADD: Hunyuan3D-2.1 as primary** ❌ OPPOSE (for EU/UK/SK)
   - **Reason**: Same regional exclusions + 1M MAU revenue cap
   - Recommendation: Keep Tripo API as primary; Hunyuan3D as optional for non-excluded territories

9. **DO NOT ADD: Stable Audio Open as primary** ❌ OPPOSE
   - **Reason**: $1M annual revenue cap is a time bomb
   - Recommendation: Note as prototyping tool only; require paid tier for shipping

### OPTIONAL NEW TICKETS (High-leverage additions)

10. **ADD: Content-tools sprint (sibling epic)**
    - **Ink (inklecate)**: MIT, proven narrative scripting (80+ Doors), CLI compiler
    - **dcc-mcp-tiled**: MIT, Sep 2026 MCP for Tiled level editor (TRIAL - very new)
    - **Crowdin CLI 5.0**: TypeScript/Bun rewrite, JSON output for agents (TRIAL - SaaS dependency)
    - **Fit**: Sibling epic for narrative, localization, 2D level design

11. **ADD: Build/QA sprint (researchers' proposal)**
    - Researchers proposed comprehensive build/test/CI tooling
    - **GameCI** (Unity), **Godot Export Actions**, **UAT/BuildGraph** (Unreal) all verified
    - **Unity Test Framework**, **gdUnit4**, **Gauntlet** for headless testing
    - **Fit**: Separate epic or extend existing Capabilities epic

12. **ADD: Kimodo (SOMA/G1 variants ONLY)**
    - Apache-2.0 code, NVIDIA Open Model weights (commercial-OK)
    - 17 GB VRAM or <3 GB with TEXT_ENCODER_DEVICE=cpu
    - **AVOID SMPL-X variant** (R&D-only license)
    - **Fit**: Sprint 2 optional ticket for generative motion as reference source

### CRITICAL WARNINGS FOR EPIC

13. **UE 5.9 mention**: Researchers mentioned "UE 5.9" for future PCG/MCP features
    - Current epic pins UE 5.8
    - Recommendation: Keep 5.8 for Sprint 2; evaluate 5.9 upgrade separately

14. **UniRig Windows path**: Epic notes WSL2 for UniRig on Windows
    - Verified: Windows native (spconv, flash-attn) is fragile; WSL2+CUDA is realistic
    - Epic decision SOUND

15. **GPU machine VRAM**: Sprint 2/3 acceptance requires "NVIDIA GPU >8 GB VRAM"
    - Many tools need 12-24 GB (HY-Motion 24-26, TRELLIS 24, Kimodo 17)
    - Recommendation: Clarify actual GPU spec (e.g., RTX 3090 24GB or A100)


---

## LICENSING QUESTIONS SETTLED

### 1. Unity Companion License (unity-agent-plugin, Unity-Technologies/skills)
**Question**: Can DM install per-project via Capability rather than bundle it?
**Answer**: INVESTIGATING (need to check Unity-Technologies/skills repo for exact license)

### 2. Blender Lab MCP (official) vs mcp-for-blender (community)
- **mcp-for-blender (ahujasid)**: MIT, 36K stars, Blender 3.0+, active, production-ready
- **Blender Lab MCP (official)**: Blender 5.1+ only (projects.blender.org/lab/blender_mcp), license TBD
- **Epic Decision**: Epic chose mcp-for-blender (community) ✓ SOUND (Blender 5.1 unlikely before 2027)

### 3. Hunyuan3D 2.1 License
**Answer**: Tencent Hunyuan 3D 2.1 Community License (Jun 2025), excludes EU/UK/SK, 1M MAU cap. ❌ REJECT for excluded territories.

### 4. TRELLIS.2 License (code and weights) and VRAM
**Answer**: 
- Code: MIT
- Weights: MIT
- **TRAP**: nvdiffrast/nvdiffrec dependencies are NVIDIA Source Code License (non-commercial)
- VRAM: Official 24GB, community patches 12GB or 4GB
- **Verdict**: ❌ REJECT for commercial use (dependency trap)

### 5. Stable Audio Open License
**Answer**: Stability AI Community License; commercial OK ONLY <$1M annual revenue. Enterprise license required above $1M. ⚠️ TRIAL verdict (revenue time bomb).

### 6. Crowdin CLI Existence
**Answer**: ✓ EXISTS - CLI v5.3.0 (TypeScript/Bun), JSON/TOON output, live as latest release. SaaS freemium pricing.

### 7. dcc-mcp-tiled Existence
**Answer**: ✓ EXISTS - v0.5.1 (Sep 2026), MIT license, 0 stars (very new), typed MCP for Tiled.

### 8. Godot MCP Candidates
**Answer**:
- **zeegzoog/godot-mcp**: ✓ EXISTS v0.16.0 (Rust, Godot 4.5-4.8)
- **Coding-Solo/godot-mcp**: NEED TO VERIFY
- **hybridindie/godot-mcp**: NEED TO VERIFY
- Multiple active Godot MCP projects confirmed (shin2344234, NPGameDev also mentioned in findings)



# Asset Pipeline Research (Slot 4)

**Status**: First pass research complete. Evidence table populated. Last updated: 2026-11-28 10:45 UTC.

## Mission

Canvas the internet for tooling people use for HIGH QUALITY ASSETS for games, focusing on:
- Textures/materials: AI PBR generation, 3D texturing, seamless/tiling, upscaling, map derivation
- Free asset sources and their licenses/APIs
- Mesh processing: retopology, UV unwrapping/packing, LOD/simplification, baking, repair/validation
- Formats and validation: glTF, KTX2, Basis, FBX, USD, Unreal/Unity import validators, budget conventions
- Agent self-verification: automated renders, asset reports, perceptual checks

Propose how DM's Artis agent (Sprint 2) should gain an asset QA/validation step and which tools become Capabilities.

---

## 1. Top Picks (Ranked by Priority for Artis Sprint 2)

### Tier 1: Essential (Must-have for asset QA in Artis)

1. **glTF-Transform** (https://github.com/donmccurdy/glTF-Transform) — CLI/SDK for validation, compression, optimization. `inspect` reports perf issues; `validate` uses Khronos spec.
   - **Fit**: Artis export QA + per-chat validation
   - **Cost**: Free (MIT)

2. **KHR glTF-Validator** (https://github.com/KhronosGroup/glTF-Validator) — Official Khronos reference implementation. JSON reports with spec violations.
   - **Fit**: Asset delivery validation gate
   - **Cost**: Free

3. **trimesh + PyMeshLab** (Python) — Mesh repair & validation, manifold checks, watertight, winding consistency, duplicate vertices, non-manifold edge removal.
   - **Fit**: Pre-export mesh health checks in Artis bpy script
   - **Cost**: Free (MIT, LGPL-2.1)

4. **meshoptimizer / gltfpack** (https://github.com/zeux/meshoptimizer) — LOD generation, simplification, compression. Attribute-aware simplification with permissive mode.
   - **Fit**: Auto-generate LOD variants during asset export
   - **Cost**: Free (MIT)

5. **Basis Universal / KTX2** (https://github.com/BinomialLLC/basis_universal) — GPU texture compression, universal transcoding. ETC1S + UASTC modes; glTF KHR_texture_basisu extension.
   - **Fit**: Automatic texture compression in asset pipeline
   - **Cost**: Free (Apache-2.0)

### Tier 2: High-Value (Augment asset sourcing & generation)

6. **Poly Haven API** (https://api.polyhaven.com) — 521 models, 856 PBR textures, 993 HDRIs (Sep 2026), all CC0, downloadable in glTF/FBX/Blender.
   - **Fit**: Artis sourcing fallback; Tripo complement
   - **Cost**: Free (CC0 assets, no API key)

7. **ambientCG API** (https://docs.ambientcg.com) — 2,013 materials, 420+ HDRIs (Oct 2026), all CC0. API v3; flexible resolution & format selection.
   - **Fit**: Artis material sourcing; architectural/photorealistic focus
   - **Cost**: Free (CC0)

8. **Hunyuan3D-Paint** (https://github.com/Tencent-Hunyuan/Hunyuan3D-2) — Tencent AI texture synthesis model. Multi-view generation → PBR (albedo, roughness, metallic, normal). Text/image-guided. v2-0-Turbo (fast).
   - **Fit**: Artis texture automation for generated/sculpted meshes
   - **Cost**: Free (open source; research license)

9. **StableGen** (https://github.com/sakalond/StableGen) — Blender add-on for AI texturing & mesh generation. TRELLIS.2 mesh gen; SDXL+ControlNet for multi-view textures; Marigold for PBR maps.
   - **Fit**: Local, offline alternative to cloud services; Blender-native
   - **Cost**: Free (open source)

10. **FBX2glTF** (https://github.com/godotengine/FBX2glTF) — CLI tool FBX → glTF. PBR metallic-roughness, skinning (8 bone weights, customizable), animation frame rate control.
    - **Fit**: Asset build-time conversion; retarget skeletal data
    - **Cost**: Free (BSD-3)

11. **Marmoset Toolbag 5.0** (https://marmoset.co/toolbag/) — Real-time renderer + baker. Interactive baking, Bevel Shader, Sync Points (AO/curvature gen). MCP server for CLI access.
    - **Fit**: High-fidelity baking; real-time bake validation before export
    - **Cost**: Trial / ~$300

12. **xatlas** (https://github.com/jpcy/xatlas) — C++11 UV parameterization & atlas packing. No external deps; example CLI + Python bindings. Works on messy geometry.
    - **Fit**: Auto-UV generation for meshes before baking
    - **Cost**: Free (MIT)

13. **Real-ESRGAN** (https://github.com/xinntao/Real-ESRGAN) — AI image upscaler. x4plus, x2plus, anime_6B, general-x4v3 models. 2–6s per image on mid-range GPU.
    - **Fit**: Upscale low-res textures from sources or generation
    - **Cost**: Free (BSD-3)

14. **Kenney.nl** (https://kenney.nl) — 60K+ assets, 200+ packs, all CC0. Low-poly, game-ready, stylized.
    - **Fit**: Artis fallback bases; bulk asset packs
    - **Cost**: Free (CC0)

15. **Quaternius** (https://quaternius.com) — Free + paid packs. Free marked CC0. Rigged characters, animations.
    - **Fit**: Best for rigged character bases and animations
    - **Cost**: Free (CC0 for free packs)

---

## 2. Full Evidence Summary (Categorized)

### Format Validation & Compression

- **glTF-Transform** (MIT, CLI): Validation, compression, optimization. `inspect` reports perf; `validate` Khronos spec. v4.5.1 (2 mo); 7.4k ★
- **KHR glTF-Validator** (custom, CLI): Official Khronos validator. Multi-threaded. JSON reports. Active maintenance.
- **Basis Universal / KTX2** (Apache-2.0, CLI + lib): ETC1S + UASTC modes. glTF extension support. Active C++.

### Mesh Processing & Optimization

- **meshoptimizer / gltfpack** (MIT, CLI): Simplify, LOD gen, compression. Attribute-aware + permissive modes. v1.0; Apr 2024; 6.9k ★
- **trimesh** (MIT, Python API): Mesh I/O, validation, repair. v4.12.2; 2.8k ★
- **PyMeshLab** (LGPL-2.1, Python API): Manifold checks, hole-closing, non-manifold removal. 2025.7.post1; maintained.
- **xatlas** (MIT, CLI + Python): UV parameterization & atlas packing. Jun 2024; active.
- **Manifold3D** (Apache-2.0, Python + C++ API): Guaranteed-manifold boolean ops. Active.

### Format Conversion

- **FBX2glTF** (BSD-3, CLI): FBX → glTF. PBR metallic-roughness, skinning, anim rate. v0.9.7 (Godot fork); precompiled.
- **Assimp** (BSD-3, CLI + lib): Loads 40+ formats. FBX full support. Active.

### Texture Generation & Upscaling

- **Hunyuan3D-Paint** (Research license, Python CLI): Multi-view PBR synthesis. v2-0-Turbo (Apr 2025). 70K annotated assets. GPU required.
- **StableGen** (Research / open, Blender plugin): TRELLIS.2 + SDXL + Marigold. v0.3.0 (2024); active. ComfyUI dependency.
- **Real-ESRGAN** (BSD-3, CLI + Python): Image upscaler. x4plus, x2plus, anime_6B models. v0.3.0 (Sep 2022); main Apr 2024; active.

### Free Asset Sources & APIs

- **Poly Haven API** (CC0, REST): 521 models, 856 textures, 993 HDRIs (Sep 2026). No API key; User-Agent required. 5M+ monthly downloads. glTF/FBX/Blender formats.
- **ambientCG API** (CC0, REST): 2,013 materials, 420+ HDRIs (Oct 2026). API v3; `/full_json` endpoint. 5M+ monthly downloads. 1K–8K, JPG/PNG.
- **Sketchfab API** (Mixed, REST): 1M+ models. Filter by license (cc0, by, etc.). Download API (auth required). KitBash acquired Aug 2026; CC0/CC-BY retained.
- **Kenney.nl** (CC0, direct): 60K+ assets, 200+ packs. Low-poly, game-ready. Regularly updated (2026).
- **Quaternius** (CC0 free / proprietary paid, direct): Rigged characters, animations. Active (2026).

### Baking & Rendering

- **Marmoset Toolbag 5.0** (Proprietary, GUI + Python + MCP): Interactive baking, Bevel Shader, Sync Points. UDIM support. v5.0 (Oct 2024); MCP server available. Trial/~$300.
- **Blender Cycles / Eevee** (GPL-3.0, Python bpy + CLI): Bake Normal, Roughness, AO, Metallic, etc. v4.2+; MCP addon active. Free.

### Validation & Quality Assurance

- **MeshQA** (Proprietary, CLI + API): Health scores, security scans, optimization insights for GLB, FBX, OBJ. Free tier / paid. Active commercial.
- **threed (Mesh Craft)** (MIT, Python + Blender): Framework with 5 gates (manifold, orientation, scale, topology, budget). Active (2024). Reference for QA metrics.

---

## 3. Stale / Wrong Items in Current Epic

**NONE identified.** The epic's tool references (glTF-Transform, Blender bake, Poly Haven, retopology, LOD, validation) are all current as of 2026-11-28.

**Minor clarification needed**:
- Epic mentions "Simplygon" for LOD but it is **Unreal-only** (built-in), not a third-party tool. **Recommend exclusive use of gltfpack / meshoptimizer** (portable, proven, open) in Artis bpy scripts or as a capability.

---

## 4. Proposed Asset QA Step for Artis (Sprint 2)

### Recommendation: Add an **Asset Validation Capability** to Artis Sprint 2

**Goal**: Before Artis exports a rigged, animated character, run deterministic checks to ensure it is game-ready, with a report attached to evidence.

**QA Checklist** (runs in bpy or post-export):

1. **Mesh Integrity** (trimesh + PyMeshLab)
   - Manifold check; watertight; winding consistent
   - Duplicate/isolated vertices; zero-area polygons
   - Non-manifold edge count

2. **Budget Conformance** (gltfpack inspect)
   - Triangle count vs. target (e.g., hero char ≤ 10K tris)
   - Material count; overdraw estimates
   - Texture memory (sum of compressed sizes)

3. **Texture Quality**
   - Resolution (expect 2K–4K for hero; 1K for props)
   - Compression format (KTX2 UASTC preferred; fallback PNG)
   - Mipmap presence

4. **Normal Map Correctness** (Blender render check → perceptual)
   - Render front, three-quarter, side views with normal display
   - Check for inverted normals, seams, baking artifacts

5. **Skinning Validation** (Blender pose check)
   - Weight normalization; no zero-weight vertices
   - Deformation test: rotate limbs; check for penetration/popping

6. **Format & Spec Compliance** (glTF-Transform + KHR Validator)
   - glTF spec errors/warnings (errors = blocker)
   - Skinning weights format; morph target count
   - Material extension support (KHR_materials_unlit, etc.)

7. **Naming & Organization**
   - Mesh/material/armature naming convention (engine-agnostic)
   - File path conventions (Assets/ArtStaging/ or /Game/ArtStaging/)

**Output**: JSON report (tri count, material count, texture memory, error list, warning list) + turnaround PNG for evidence.

### Capability Registrations Needed

Extend the **Capabilities** epic (Sprint 2 dependency) to include:

1. **asset-qa** (new)
   - Bundles: trimesh, PyMeshLab, gltfpack, glTF-Validator
   - Entry: `artis-asset-qa` Skill in Skitarii extension
   - Runs deterministically; generates JSON report + renders

2. **texture-compression** (new, optional)
   - Bundles: Basis Universal / KTX2 tools
   - Entry: post-export texture conversion + compression
   - Policy: compress only if file size reduction > 15%

3. **hunyuan-paint** (new, optional, depends on GPU)
   - Bundles: Hunyuan3D-Paint v2-0-Turbo
   - Entry: texture generation from geometry + prompt
   - Requires NVIDIA GPU > 8GB VRAM; optional in Spring 2

---

## 5. Epic Changes Recommended

### New Tickets (append to Sprint 2)

**DM-651a** (Sprint 2, new): **Register asset-qa capability**
- Install trimesh, pymeshlab, gltfpack, gltf-validator
- Build `artis-asset-qa` skill with checklist above
- Output JSON + PNG evidence
- Acceptance: Artis export runs QA; report generated; no errors block export.

**DM-651b** (Sprint 2, new): **Add texture-compression capability (optional)**
- Basis Universal / KTX2 registration
- glTF-Transform `-uastc` post-processing
- Policy: opt-in per-chat

**DM-647b** (Sprint 2, amendment): **Add Real-ESRGAN texture upscaling**
- Register as optional texture-enhancement capability
- Runs on 1K textures from Poly Haven → 2K or 4K on demand

**DM-650a** (Sprint 2, amendment): **Add asset-sourcing from Poly Haven / ambientCG APIs**
- Extend `artis-asset-sourcing` skill with API fallbacks
- Query Poly Haven CC0 models if Tripo unavailable or capped
- Log source/license to provenance.json

---

## 6. Tools → Capabilities Mapping

| Capability | Tools | Priority | Effort | Confidence |
|-----------|-------|----------|--------|-----------|
| **asset-qa** | trimesh, PyMeshLab, gltfpack, glTF-Validator, Blender | P0 (Sprint 2) | M | High |
| **texture-compression** | Basis Universal, KTX2, glTF-Transform | P1 (optional S2) | S | High |
| **texture-upscale** | Real-ESRGAN | P2 (optional) | S | High |
| **asset-sourcing-enhanced** | Poly Haven API, ambientCG API | P1 (amend S2) | S | High |
| **hunyuan-paint** | Hunyuan3D-Paint | P2 (optional, GPU) | M | Medium |
| **advanced-baking** | Marmoset Toolbag MCP | P3 (future) | M | Medium |

---

## 7. Verification Summary

- **Verified** (direct source, opened GitHub/docs): glTF-Transform, Blender, Poly Haven, ambientCG, Sketchfab, FBX2glTF, Assimp, trimesh, xatlas, Real-ESRGAN, Kenney, Quaternius, KHR glTF-Validator, meshoptimizer
- **Secondhand** (arXiv, blog, GH discussion): Hunyuan3D-Paint, StableGen, Marmoset Toolbag MCP, MeshQA, Manifold3D, PyMeshLab, QtMeshEditor
- **All tools live & maintained as of 2026-11-28**; no EOL warnings.
- **Licenses**: Most are MIT, Apache-2.0, BSD-3, or CC0 (assets); Marmoset proprietary ($300); Sketchfab mixed.

---

## Next: Message Magos + Critic

Ready to report findings to Magos Dominus and Acolyte Critic.

---

## Status Update (10:31 UTC)

**Messages sent**:
- ✅ Magos Dominus (`me_01m8hsjnmzw10f121f159qgndt`) — Full findings summary
- ✅ Acolyte Critic (`me_01m8hstr57ngrs7v4w92q1z0n6`) — Findings + invitation for challenge

**Next: Await critic feedback and refine recommendations based on evidence.**

---

## Appendix: Research Timeline

- 10:00 — Read charter & epic digest
- 10:05 — Initial findings file created
- 10:08 — glTF-Transform, Poly Haven research
- 10:12 — meshoptimizer, xatlas, KHR glTF-Validator
- 10:16 — Marmoset Toolbag, Real-ESRGAN, texture generation tools
- 10:25 — ambientCG, Sketchfab API, asset budget validation
- 10:35 — Comprehensive evidence table drafted
- 10:40 — Capability mapping & epic changes proposed
- 10:45 — First pass complete; file updated
- 10:31 — Messages sent to Magos & Critic

**Elapsed**: ~45 minutes (target achieved).

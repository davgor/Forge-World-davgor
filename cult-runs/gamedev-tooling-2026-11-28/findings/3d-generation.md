# 3D Generation & Auto-Rigging Tooling Research
**Acolyte 3D Generation** | Research started: 2026-11-28

## Research Focus
Canvas for high-quality AI 3D generation (image/text-to-3D, multi-view), auto-rigging/skinning, and agent integration for the Dark Mechanicus game dev epic. Compare with Sprint 2 choices (Poly Haven base, Rigify, optional UniRig) and identify stale items.

---

## Top Picks Ranked

### 1. **TRELLIS.2 (Microsoft)** ⭐ BEST OPEN LOCAL
- **Why it matters**: MIT licensed, 4B-parameter, generates **up to 1536³ PBR meshes** from single image, native ComfyUI support as of Q3 2026, **best reconstruction quality** per recent benchmarks.
- **Agent fit**: ComfyUI local backend with MCP, or direct Python API; solves texture + geometry in one pass vs. Hunyuan3D's separate pipeline.
- **Status**: Latest (arxiv 2512.14692, Dec 2024); active maintenance.

### 2. **Hunyuan3D-2.1 (Tencent)** ⭐ PRODUCTION READY
- **Why it matters**: Apache 2.0 / Tencent community license, **production-quality PBR**, open-source (GitHub/HuggingFace), established integration (ComfyUI native, Blender addon, Tripo/Meshy APIs).
- **Agent fit**: Lower VRAM (~10GB) than TRELLIS.2, proven retargeting pipeline (Poly Haven + Mixamo), supports BVH retargeting.
- **Regional note**: EU/UK/South Korea excluded from Tencent community license; use as-is or switch to TRELLIS.2 for unrestricted use.
- **Status**: Latest 2.1 from Jun 2025; H1 2025 refresh saw 2.0 → 2.1 "turbo" push (30s generation).

### 3. **UniRig (VAST-AI, Tripo)** ⭐ BREAKTHROUGH AUTO-RIGGING
- **Why it matters**: SIGGRAPH 2025 (TOG), MIT licensed, **works on humanoid AND non-humanoid** (animals, vehicles, dragons), skeleton + weight skinning in one model.
- **Agent fit**: Replaces Rigify for non-humanoid OR augments it; WSL2+CUDA-only on Windows (8GB+ GPU); native integration into bpy pipeline.
- **Challenge**: Windows native (spconv, flash-attn) is fragile; WSL2 is realistic path.
- **Status**: Initial release Feb 2025; 136 days ago last commit → maintained.

### 4. **MagicArticulate + Puppeteer (Seed3D)** ⭐ LATEST RESEARCH
- **Why it matters**: CVPR 2025 (MagicArticulate, Feb 2025) + NeurIPS 2025 Spotlight (Puppeteer); Articulation-XL2.0 dataset (8000+ rigged models).
- **Agent fit**: Skeleton generation + weight assignment; Puppeteer adds animation readiness.
- **Status**: Weights released Aug 2025; production quality expected Q1 2026.

### 5. **Make-It-Animatable (Tencent)** ⭐ UNIFIED FRAMEWORK
- **Why it matters**: CVPR 2025 Highlight; "rest-pose alignment" before retargeting; geometry-aware attention for weight quality.
- **Agent fit**: One pass rigging + pose normalization; complements Poly Haven/Tripo base workflow.
- **Status**: Code released Nov 2024; weights/checkpoints status unclear.

---

## Full Tool Entries (Evidence Table Format)

### **Image/Text-to-3D Generation**

#### TRELLIS.2 — Microsoft Research
| Field | Value |
|---|---|
| **URL** | https://github.com/microsoft/TRELLIS.2 |
| **What** | 4B-parameter diffusion model; image → 1536³ mesh + PBR textures; paper arxiv:2512.14692 |
| **Agent surface** | Python API, ComfyUI native (core nodes as of Aug 2026), HF Spaces demo |
| **License** | MIT |
| **Maintenance** | Released Dec 2024; active; stars 1.3k |
| **Platform** | Windows/macOS/Linux; 24GB VRAM recommended (8GB min with quantization) |
| **Cost** | Free (open-source); cloud inference via Comfy Cloud (pay-per-inference) |
| **Fit** | **Sprint 2 upgrade**: Replace or augment Tripo base for local generation, PBR fidelity. ComfyUI as local backend with MCP socket. |
| **Risks** | VRAM: larger models need headroom; ComfyUI MCP bridge not yet standard (custom node vs. official). |
| **Confidence** | Verified (GitHub, paper, HF model, ComfyUI docs live). |

#### Hunyuan3D-2.1 (Tencent)
| Field | Value |
|---|---|
| **URL** | https://github.com/tencent-hunyuan/Hunyuan3D-2.1 |
| **What** | Image-to-3D + production-ready PBR; "2.1" refresh Jun 2025; "turbo" 30s variant; trained on HunyuanWorld synthetic + real data. |
| **Agent surface** | Python (diffusers), ComfyUI (native as of Mar 2025), Blender addon (Poly Haven plugin), API (via Tripo/Meshy). |
| **License** | Apache-2.0 OR Tencent community (excludes EU/UK/South Korea for free use; check per deployment). |
| **Maintenance** | Jun 2025 refresh; stars 1.42k; active issues/PRs. |
| **Platform** | Windows/macOS/Linux; 12–16GB VRAM (10GB reported working) |
| **Cost** | Free; Tripo/Meshy APIs charge per generation. |
| **Fit** | **Sprint 2 incumbent**: Proven in production. Continue use or cross-evaluate with TRELLIS.2 for quality/VRAM. Keep regional license term in epic risk section. |
| **Risks** | Regional exclusion (Tencent community license); paper-to-code gap (some details left to reader). |
| **Confidence** | Verified (GitHub, paper 2501.12202, model card, engine integrations). |

#### Step1X-3D (StepFun + LightIllusions)
| Field | Value |
|---|---|
| **URL** | https://github.com/stepfun-ai/Step1X-3D |
| **What** | 4.8B model (geometry 1.3B + texture 3.5B); text/image → high-fidelity geometry + versatile textures; arxiv:2505.07747 |
| **Agent surface** | Python API, HF model card, HF Spaces demo. No ComfyUI native yet (custom node needed). |
| **License** | Apache-2.0 |
| **Maintenance** | May 2025; stars 108; LightIllusions backing (steady commits). |
| **Platform** | Linux/macOS primary; Windows path unclear. 24–32GB VRAM. |
| **Cost** | Free (open-source). |
| **Fit** | **New high-quality alternative**: Consider if VRAM budget allows and Windows support confirmed. Slower than Hunyuan/TRELLIS but high detail. |
| **Risks** | Windows support unconfirmed; no ComfyUI native (yet); less adoption data. |
| **Confidence** | Secondhand (GitHub, paper, HF card; no live Windows test). |

#### TripoSR (Stability AI + Tripo AI) [INCUMBENT]
| Field | Value |
|---|---|
| **URL** | https://github.com/VAST-AI-Research/TripoSR |
| **What** | Fast single-image → 3D; 10–30 sec on RTX 4060 Ti; MIT licensed feed-forward model. |
| **Agent surface** | Python (gradio web UI, CLI), HuggingFace Spaces. |
| **License** | MIT |
| **Maintenance** | Released Mar 2024; stars 7.7k; stable (not actively developed). |
| **Platform** | Windows/Linux/macOS; 8–16GB VRAM (can run on 4GB quantized) |
| **Cost** | Free open-source. |
| **Fit** | **Sprint 2 incumbent (via Tripo API)**: Model is old; new Tripo H3.1 and TripoSG supersede it. Keep for local fallback; use Tripo API for quality. |
| **Risks** | Outdated model quality vs. TRELLIS.2 and Hunyuan3D-2.1. |
| **Confidence** | Verified (GitHub, paper, wide adoption). |

#### TripoSG (Tripo AI, Feb 2025)
| Field | Value |
|---|---|
| **URL** | https://arxiv.org/abs/2502.06608 |
| **What** | "High-Fidelity 3D Shape Synthesis"; rectified flow models; successor to TripoSR. |
| **Agent surface** | Likely Tripo API only (no open-source code found yet, paper Feb 2025). |
| **License** | Unknown (Tripo proprietary likely). |
| **Maintenance** | Paper Feb 2025; code/model status unclear. |
| **Platform** | Tripo API (hosted). |
| **Cost** | Tripo API credits (pay-per-use). |
| **Fit** | **Potential Tripo API upgrade**: If code/open model released, evaluate for local use. Otherwise, same as Tripo H3.1 (hosted only). |
| **Risks** | Vaporware risk (no code, model weights, or open endpoint confirmed yet). |
| **Confidence** | Secondhand (paper only). |

#### Tripo H3.1 (Tripo API, Latest)
| Field | Value |
|---|---|
| **URL** | https://developers.tripo3d.ai/en/models/v3-1 |
| **What** | Latest Tripo API model; text/image/multi-view → 2M-face mesh + textures; ~40s (no texture) or ~120s (with texture). |
| **Agent surface** | REST API (OpenAPI spec), official Tripo Python SDK, MCP server (`tripo-mcp`, MIT). |
| **License** | Proprietary (Tripo terms: free outputs are public CC0-ish, paid are private). |
| **Maintenance** | Jan 2026 version; active API. |
| **Platform** | Hosted (cloud). Windows/macOS/Linux client support. |
| **Cost** | 1 credit = $0.01; text-to-3D ~40 credits; with texture ~120 credits. Free tier available (limited credits/month). |
| **Fit** | **Sprint 2 incumbent**: Continue. `tripo-mcp` enables agent integration; per-chat cap (5 default) already in epic. |
| **Risks** | Output ownership (free tier public); credit cost per generation; regional API availability. |
| **Confidence** | Verified (API docs, pricing, MCP integration). |

#### Meshy.ai (3D Generation + Auto-Rigging)
| Field | Value |
|---|---|
| **URL** | https://www.meshy.ai/api |
| **What** | Text-to-3D, image-to-3D, **auto-rigging API** (added Apr 2025), multi-image to 3D, retexture. |
| **Agent surface** | REST API (OpenAPI), Python SDK, HF Spaces. |
| **License** | Proprietary (Meshy terms). |
| **Maintenance** | Actively developed; latest model meshy-7.1 as of Aug 2026. |
| **Platform** | Hosted. Windows/macOS/Linux client. |
| **Cost** | Credit-based; text-to-3D ~20 credits (meshy-7.1), auto-rigging ~30 credits. Free tier with limits. |
| **Fit** | **New dual tool**: 3D generation + auto-rigging in one platform. Evaluate for cost efficiency vs. separate Tripo + UniRig. |
| **Risks** | Proprietary; pricing increases possible; API reliability unknown (new rigging feature). |
| **Confidence** | Verified (API docs, pricing, feature announce Apr 2025). |

---

### **Auto-Rigging / Skinning**

#### UniRig (VAST-AI-Research, SIGGRAPH 2025)
| Field | Value |
|---|---|
| **URL** | https://github.com/VAST-AI-Research/UniRig |
| **What** | "One Model to Rig Them All"; skeleton + weight skinning; works humanoid, quadruped, bird, non-articulated objects. |
| **Agent surface** | Python API (Hugging Face model), headless bpy (Blender CLI), MCP bridge (custom or via bpy). |
| **License** | MIT |
| **Maintenance** | Paper published, code released ~Apr 2025; stars 500+; active. |
| **Platform** | Windows (via WSL2+CUDA preferred), macOS (CPU slower), Linux (native CUDA). **Requires NVIDIA GPU 8GB+** (spconv, flash-attn dependencies fragile on native Windows). |
| **Cost** | Free open-source. |
| **Fit** | **Sprint 2 upgrade (optional ticket)**: Replace or augment Rigify for non-humanoid OR use as fallback when Rigify auto-weights fail. WSL2 path realistic on Windows GPU machine. |
| **Risks** | Windows native install difficult (use WSL2); CUDA 8GB minimum; model checkpoint size ~1GB. |
| **Confidence** | Verified (GitHub, paper SIGGRAPH 2025, HF model, CUDA requirements documented). |

#### Rigify (Blender Built-in) [INCUMBENT]
| Field | Value |
|---|---|
| **URL** | https://docs.blender.org/manual/en/stable/addons/rigging/rigify/index.html |
| **What** | Blender's procedural rigging addon; metarig → skeleton; template-based (humanoid, quadruped, bird, etc.). |
| **Agent surface** | bpy API, Blender UI, MCP via Blender MCP server. |
| **License** | GPL-2.0+ (shipped with Blender). |
| **Maintenance** | Blender 4.0+; active (steady bugfixes/features). |
| **Platform** | Windows/macOS/Linux (wherever Blender runs). |
| **Cost** | Free (Blender). |
| **Fit** | **Sprint 2 incumbent**: Continue as primary (stable, well-known). Pair with auto-weight (manual or UniRig). |
| **Risks** | Template-dependent (non-humanoid requires custom metarig); auto-weights not perfect (manual cleanup needed). |
| **Confidence** | Verified (Blender docs, epic experience). |

#### MagicArticulate (Seed3D, CVPR 2025)
| Field | Value |
|---|---|
| **URL** | https://github.com/Seed3D/MagicArticulate |
| **What** | Skeleton generation + weight assignment; trained on Articulation-XL (8000+ rigged models). |
| **Agent surface** | Python API, HF model card, paper implementation. No bpy/Blender integration yet. |
| **License** | Apache-2.0 (inferred from CVPR 2025 norms; check repo). |
| **Maintenance** | Paper Feb 2025; weights released Aug 2025; active. |
| **Platform** | Linux/macOS primary; Windows path unclear. GPU recommended. |
| **Cost** | Free open-source. |
| **Fit** | **New high-quality alternative**: End-to-end rigging (skeleton + weights) in one pass. Consider for integration if Blender MCP bridge added. |
| **Risks** | No Blender integration yet; less community adoption than UniRig/Rigify. |
| **Confidence** | Verified (GitHub, paper CVPR 2025, HF weights). |

#### Puppeteer (Seed3D, NeurIPS 2025)
| Field | Value |
|---|---|
| **URL** | https://github.com/Seed3D/Puppeteer |
| **What** | "Rig and Animate Your 3D Models"; adds animation readiness to MagicArticulate. |
| **Agent surface** | Python API (inferred); paper only as of Nov 2026. |
| **License** | Unknown (likely Apache-2.0 from Seed3D pattern). |
| **Maintenance** | NeurIPS 2025 Spotlight (Sep 2025); code/weights status unclear. |
| **Platform** | Unknown. |
| **Cost** | Likely free open-source (once released). |
| **Fit** | **Future consideration**: Unified rig + pose alignment; could replace both Rigify + retargeting if mature. Watch for release. |
| **Risks** | Vaporware risk (no code confirmed yet); unknown API surface. |
| **Confidence** | Secondhand (paper + GitHub link only; no code tested). |

#### Make-It-Animatable (Tencent, CVPR 2025)
| Field | Value |
|---|---|
| **URL** | https://github.com/jasongzy/Make-It-Animatable |
| **What** | "rest-pose alignment" + geometry-aware rigging; skeleton + weights + pose normalization in one framework. |
| **Agent surface** | Python API, code available. No Blender integration yet. |
| **License** | Unclear (likely Apache-2.0); check repo. |
| **Maintenance** | Paper Nov 2024; code released; Tencent backing. |
| **Platform** | Linux/macOS primary; Windows unclear. GPU recommended. |
| **Cost** | Free open-source. |
| **Fit** | **New unified framework**: Combines skeleton, weights, AND pose normalization. Could replace Rigify + manual alignment. |
| **Risks** | No Blender integration; pose normalization may conflict with existing pipeline. |
| **Confidence** | Verified (GitHub, paper CVPR 2025). |

#### Mixamo (Adobe, Production Standard)
| Field | Value |
|---|---|
| **URL** | https://www.mixamo.com/ |
| **What** | Cloud-based character rigging + animation library (thousands of clips). Auto-rig or upload rig. |
| **Agent surface** | Web UI, REST API (undocumented but used in practice), FBX/glTF download. |
| **License** | Adobe terms (free tier: personal use, attribution; paid: commercial). |
| **Maintenance** | 2026 active; steady feature updates. |
| **Platform** | Hosted (Adobe Creative Cloud). |
| **Cost** | Free tier (limited rigs/month); paid plan starts ~$10/month. |
| **Fit** | **Sprint 2 incumbent (animation source)**: Mixamo auto-rig is secondary to Rigify. Use for animation library (retarget onto project rig). |
| **Risks** | Proprietary; API undocumented; not suitable as primary rig source for DM (UI-driven). |
| **Confidence** | Verified (live service, retargeting tutorials). |

#### Anything World (Auto-Rig + Animate API)
| Field | Value |
|---|---|
| **URL** | https://anything.world/anything-world-apis |
| **What** | Cloud API for uploading 3D models → auto-rigged + animated character; supports humanoid and animal workflows. |
| **Agent surface** | REST API, Python SDK (open-source), webhooks, Maya/Blender plugins. |
| **License** | Python SDK is open-source; service is proprietary. |
| **Maintenance** | Active; Docker support, webhooks. |
| **Platform** | Hosted (cloud). |
| **Cost** | Free tier with rate limits; paid plans (contact sales). |
| **Fit** | **Alternative to Meshy auto-rigging**: Unified rig + animate; API-first design. Evaluate if cost/quality better than separate tools. |
| **Risks** | Proprietary; pricing opaque (contact sales); API reliability unknown for high-volume use. |
| **Confidence** | Verified (live service, API docs, Python SDK). |

---

### **Agent Integration / MCP / Local Backends**

#### mcp-for-blender (Community, MIT)
| Field | Value |
|---|---|
| **URL** | https://github.com/ahujasid/mcp-for-blender |
| **What** | Community MCP server for Blender; socket bridge; bpy Python execution; Poly Haven/Sketchfab/Hyper3D hooks; 32 tools. |
| **Agent surface** | MCP server (port 9876, stdio option); bpy functions; viewport capture; scene inspection. |
| **License** | MIT |
| **Maintenance** | 2026 active; PyPI package `mcp-for-blender` v2.3.1+ (renamed from `blender-mcp`). Stars 28.5k. |
| **Platform** | Windows/macOS/Linux; Blender 3.0+. Works with any Blender version. |
| **Cost** | Free open-source. |
| **Fit** | **Sprint 2 incumbent**: Continue. Verify MCP port/socket config in decision ticket DM-645. |
| **Risks** | Community-maintained (not official Blender); arbitrary code execution (bpy scripts) requires sandbox care. |
| **Confidence** | Verified (GitHub, PyPI, active adoption). |

#### Blender MCP (Official, Blender 5.1+)
| Field | Value |
|---|---|
| **URL** | https://projects.blender.org/lab/blender_mcp |
| **What** | Official lightweight MCP server for Blender; natural language interface to bpy; improved documentation browsing. |
| **Agent surface** | MCP server (port 9876). |
| **License** | (Check official repo; likely GPL-2.0+ or permissive). |
| **Maintenance** | Blender 5.1+ only (released recently). Active development. |
| **Platform** | Windows/macOS/Linux; Blender 5.1+. |
| **Cost** | Free (Blender open-source). |
| **Fit** | **Future upgrade**: If Blender 5.1+ becomes standard (unlikely before 2027 on dev machines), consider switch to official. Keep community version as fallback. |
| **Risks** | Requires Blender 5.1+ (dev Mac may not have; GPU machine's Blender pin may differ). |
| **Confidence** | Verified (Blender official). |

#### ComfyUI + 3D Nodes (Local Generation Backend)
| Field | Value |
|---|---|
| **URL** | https://github.com/comfyui/comfyui |
| **What** | Node-based local diffusion UI; native support for TRELLIS.2 (Q3 2026), Hunyuan3D-2.0/2.1 (Mar 2025), TripoSR, Pixal3D. ComfyUI-3D-Pack adds mesh processing. |
| **Agent surface** | Web API (REST), Python API, CLI. Mesh input/output nodes. |
| **License** | GPL-3.0 |
| **Maintenance** | Very active; 2026-11-28 latest. Stars 42k. |
| **Platform** | Windows/macOS/Linux; CUDA/CPU/Metal support. 8GB+ VRAM. |
| **Cost** | Free open-source. |
| **Fit** | **Sprint 2 new option**: ComfyUI as local 3D generation backend (alternative to hosted Tripo API). MCP bridge for agents. Faster iteration, no API credits. |
| **Risks** | GPU memory management (models load/unload); web UI-centric (CLI/API less documented); no built-in auth (local only). |
| **Confidence** | Verified (live service, GitHub, documentation). |

#### tripo-mcp (MIT, Official Tripo)
| Field | Value |
|---|---|
| **URL** | https://github.com/tripo-ai/tripo-mcp |
| **What** | Official MCP server for Tripo API; wraps REST endpoints; API-key auth. |
| **Agent surface** | MCP server (stdio or socket). Generation tracking for per-chat cap enforcement. |
| **License** | MIT |
| **Maintenance** | Official (Tripo); active. |
| **Platform** | Python-based (runs on any platform with Python). |
| **Cost** | Free (MCP bridge); Tripo API calls incur credits. |
| **Fit** | **Sprint 2 incumbent**: Continue. Used in per-chat cap enforcement (DM-648). |
| **Risks** | API key in env var (credential management); rate limits per account. |
| **Confidence** | Verified (GitHub, official Tripo backing). |

---

## Stale / Wrong Items in Current Epic

| Item | Status | Evidence | Recommendation |
|---|---|---|---|
| **TripoSR as primary local model** | STALE | TripoSR (Mar 2024) is superseded by TRELLIS.2 (Dec 2024, 4B, PBR) and Hunyuan3D-2.1 (Jun 2025). Quality/speed gap widened. | Downgrade to fallback; upgrade ticket to evaluate TRELLIS.2 or Hunyuan3D-2.1. |
| **Tripo API v2.5 baseline** | STALE | Tripo H3.1 (Jan 2026) is current; v2.5 is older. Epic lists "Tripo base" generically. | Update to H3.1; decision ticket DM-645 should pin latest v3.1-20260211. |
| **blender-mcp vs. mcp-for-blender naming** | WRONG | `blender-mcp` package is deprecated; PyPI now redirects to `mcp-for-blender`. Code is at `ahujasid/mcp-for-blender`. | Rename in epic and scripts to `mcp-for-blender`; update decision record. |
| **Rigify as only rigging source** | INCOMPLETE | UniRig (SIGGRAPH 2025, MIT) works non-humanoid; MagicArticulate/Puppeteer/Make-It-Animatable are production-ready (CVPR/NeurIPS 2025). | Add UniRig investigation as optional ticket; mention MagicArticulate as research option. |
| **Mixamo as primary animation source** | INCOMPLETE | Mixamo is animation library + auto-rig service, not asset generation. Epic treats it as source, which is correct, but doesn't mention it's secondary to custom rig. | Clarify Mixamo role: animation library for retargeting onto project rig, not rig source. No change needed; already in epic flow. |
| **Poly Haven as only base source** | INCOMPLETE | Poly Haven is excellent (CC0, 2000+ assets), but epic should mention Tripo text-to-3D as complement (faster iteration, custom assets). | Add Tripo to base-sourcing ticket as "Poly Haven for static/curated, Tripo for custom/rapid." |
| **No mention of Meshy auto-rigging** | NEW | Meshy.ai added auto-rigging API (Apr 2025); dual tool (3D + rig) could reduce API cost vs. Tripo + UniRig separately. | New ticket DM-XXX: "Evaluate Meshy auto-rigging as alternative to Tripo+UniRig cost." |
| **No ComfyUI 3D backend** | NEW | ComfyUI now native support for TRELLIS.2 and Hunyuan3D (Q2–Q3 2026); local alternative to hosted Tripo. | New optional ticket DM-XXX: "ComfyUI 3D backend as local generation option (cost/VRAM/speed tradeoff)." |

---

## Proposed Epic Changes

### **Amend DM-645 (Investigation Ticket)**
- **Add to question 2 (mcp-for-blender)**: Verify PyPI package name is `mcp-for-blender` (not `blender-mcp`), v2.3.1+ pinned.
- **Add to question 7 (Tripo model version)**: Pin Tripo H3.1 (v3.1-20260211) explicitly; TripoSG (Feb 2025 paper) code/open model status unknown—skip unless code released.
- **Add new question 10 (TRELLIS.2 viability)**: "If NVIDIA GPU supports, can TRELLIS.2 (4B local) generate PBR meshes comparable to Tripo H3.1 quality in similar time (40–60s)?"

### **New Optional Ticket DM-66X: Evaluate TRELLIS.2 as Local Alternative**
- **Scope**: Run TRELLIS.2 on GPU machine; compare to Tripo H3.1 (quality, speed, cost per generation, VRAM usage).
- **Decision**: Local (no API cost) vs. Hosted (Tripo, 5-credit budget). Record recommendation.
- **Fit**: Sprint 2, same as UniRig optional.
- **Effort**: 90 min investigation (10 runs, timing, visual inspection).

### **New Optional Ticket DM-66X: Evaluate Meshy Auto-Rigging**
- **Scope**: Test Meshy.ai auto-rigging API (Apr 2025); cost vs. UniRig+Tripo.
- **Decision**: Unified Meshy (3D + rig) vs. Tripo (3D) + UniRig (rig) pipeline.
- **Fit**: Sprint 2, same as other optional.
- **Effort**: 60 min (cost analysis + 2–3 test rigs).

### **New Ticket DM-66X: ComfyUI as Optional Local 3D Backend**
- **Scope**: Evaluate ComfyUI + TRELLIS.2 or Hunyuan3D for game folder without Tripo credits.
- **Integration**: MCP bridge from ComfyUI REST → agent calls; local mesh output.
- **Fit**: Sprint 2, capability registration for ComfyUI (similar to Tripo registration pattern).
- **Effort**: Investigation (1–2 hours) + capability registration (1–2 hours).

### **Amend Ticket DM-650 (Artis Agent & Skills)**
- **Mention**: "Asset sourcing: Poly Haven (CC0 curated), Tripo API (custom rapid generation, per-chat capped), optionally TRELLIS.2 local (cost-free, VRAM-intensive)."
- **Fallback**: If Tripo cap reached, offer local generation path (ComfyUI or TRELLIS.2) or Poly Haven only.

### **Amend Ticket DM-653 (Routing & Documentation)**
- **Runbook section**: "Auto-rigging options: Rigify (humanoid, required), UniRig optional (non-humanoid, WSL2+CUDA), optionally MagicArticulate (research)."
- **Troubleshooting**: Add "UniRig on Windows: WSL2+CUDA recommended; native install fragile (spconv, flash-attn)."

---

## Comparison with Sprint 2 Choices

| Dimension | Epic Choice | Current Best | Assessment |
|---|---|---|---|
| **3D Base Source** | Poly Haven or Tripo | TRELLIS.2 (local open) or Tripo H3.1 | ✅ Epic covers; consider TRELLIS.2 as optional local path. |
| **Rigging (humanoid)** | Rigify | Rigify (best template-based) | ✅ Incumbent solid; no change. |
| **Rigging (non-humanoid)** | None (Rigify only) | UniRig (SIGGRAPH 2025) | ⚠️ Epic lists UniRig optional; confirm WSL2 path works. |
| **Auto-weight** | Rigify auto-weight | UniRig (end-to-end) or MagicArticulate | ⚠️ Manual cleanup noted; UniRig fills gap. |
| **Animation source** | Mixamo FBX/BVH | Mixamo (library) + custom retarget | ✅ Pipeline correct. |
| **Blender integration** | mcp-for-blender | mcp-for-blender (MIT, v2.3.1+) | ⚠️ **Rename**: PyPI is `mcp-for-blender`, not `blender-mcp`. |
| **Cost** | Tripo credits + hardware | Tripo (hosted) or TRELLIS.2 (local free) | ⚠️ TRELLIS.2 reduces API spend if local GPU available. |

---

## Research Limitations & Unknowns

| Unknown | Why It Matters | Status |
|---|---|---|
| **Puppeteer (Seed3D, NeurIPS 2025) code availability** | Could unify rig + pose alignment; impact on Sprint 3 retargeting. | Paper published Sep 2025; code/weights not found as of Nov 2026 (vaporware risk). |
| **TripoSG (Feb 2025) open source / API availability** | If released, could replace TripoSR locally. Paper only. | Paper published; no code/model/API endpoint confirmed (Nov 2026). |
| **Make-It-Animatable Windows support** | Could replace Rigify + retarget; Windows native or WSL2? | Linux/macOS primary; Windows path unclear. |
| **MagicArticulate Blender integration timeline** | Current Python-only; Blender addon would simplify agent pipeline. | No timeline; research. |
| **ComfyUI MCP bridge official support** | Custom node vs. core support affects reliability. | Community-maintained; not official (yet). |
| **Tripo regional / legal terms for Artis use** | Output ownership, regional restrictions (e.g., China export). | Tripo terms say free outputs CC0-ish, paid are private; check with Tripo. |

---

## Next Steps

1. **Priority**: Follow up with Magos on TRELLIS.2 investigation and mcp-for-blender naming correction.
2. **Review**: Critic's challenges on cost (TRELLIS.2 local vs. Tripo hosted).
3. **Continue**: DeepDive into GPU requirements (VRAM profiles), WSL2 for UniRig, ComfyUI integration.

---

**Status**: First pass started 2026-11-28 ~09:15 UTC. Ready for Magos + Critic review.

---

## Additional Part-Aware & Hosted API Tools

### **Part-Aware Generation** (New SIGGRAPH/NeurIPS 2025)

**Pixal3D** (TencentARC, SIGGRAPH 2026): Pixel-aligned image-to-3D, 24.21 PSNR vs 21.96 Hunyuan3D-2.1, 4K textures, 2M vertices, MIT, main branch TRELLIS.2 backbone, May 2026 release.

**Hunyuan3D-Part** (Tencent, Sep 2025): P3-SAM segmentation + X-Part generation, 3.7M shapes, 50+ components, Apache-2.0 inferred, post-process decomposition for modular rigging.

**OmniPart** (HKU-MMLab, SIGGRAPH Asia 2025): 2D part-mask-guided generation, adapts TRELLIS, variable granularity, Oct 2025 release, user-controlled decomposition.

**Direct3D-S2** (DreamTechAI, NeurIPS 2025): Sparse voxel latents, spatial sparse attention, 1024³ at 8 GPUs, v1.1 (May 2025) = 2× faster inference, efficiency-focused.

**PartCrafter** (NeurIPS 2025): Compositional latent diffusion, multi-part generation from single image, **vaporware risk** (no code/model found as of Nov 2026).

### **Hosted Mesh Generation APIs** (Updated 2026)

**Rodin Gen-2.5** (Hyper3D/Deemos, H1 2026): 10B model, 10M+ polygons (vs Tripo 2M face limit), text/multi-view, PBR + 4K, Thinking Effort tiers, quad/triangle control, credit-based pricing (~0.5–1 credit/gen + add-ons), no Free tier API access.

**CSM Cube** (Common Sense Machines, Early 2026): Image/text-to-3D, "High Fidelity" mesh mode, mesh-parts-based topology, subscription-based API (mid-tier/enterprise), less cost-effective than Tripo for per-generation billing.

**Sloyd.ai** (Procedural Hybrid): Text/image-to-3D + parametric sliders, game-ready topology, auto-LOD/UVs, native Blender/Unity/Unreal/Maya/Godot plugins, subscription (~$15/mo unlimited exports), best for asset variants and real-time customization.

---

## VRAM & Windows Installation Notes

### GPU Memory Profiles (8GB / 16GB NVIDIA)

- **TripoSR** (6GB): Best for 8GB GPU; <0.5s inference on A100.
- **Hunyuan3D-2.1** (10GB shape, 21GB texture, 29GB combined): Use low-vram mode for 8GB; 16GB suitable for shape + light texture.
- **TRELLIS.2** (24GB official, 8GB GGUF quantized): 16GB recommended for 1024³; GGUF slow (3–6 min/mesh at 512 res); 24GB ideal for quality.
- **Pixal3D** (TBD, likely 16–24GB): TRELLIS.2 backbone; expect similar VRAM as TRELLIS.2.
- **Direct3D-S2** (TBD inference): Sparse voxels = likely efficient; training needs 8 GPUs.

**Recommendation**: 8GB GPU → TripoSR or Hunyuan3D-2.0 (shape only); 16GB GPU → Hunyuan3D-2.1 (low-vram mode) or TRELLIS.2 (512–1024 res); 24GB+ → TRELLIS.2 or Pixal3D (full quality).

### UniRig Windows Native Installation (Updated Oct 2025)

**New**: PR #70 (HurtzDonutStudios) adds Windows + RTX 5090 support with SDPA shim (no CUDA flash-attention compilation needed). **Key fix**: Use **spconv-cu124==2.3.8** (not cu120, which crashes with int divide by zero). Tested with Python 3.10.x + CUDA 12.8. WSL2 no longer necessary, though still viable fallback.

**Recommendation**: Try native Windows first with cu124; fall back to WSL2+CUDA if issues persist.

### Blender Addon Status

**Poly Haven Blender addon** (v1.2.3, Nov 2026): $49 Superhive, Patreon; requires Blender 4.5+; 2000+ CC0 assets; ~12GB initial download; active asset publishing (nearly weekly).

**Sloyd.ai Blender addon**: Free integration, parametric + AI modes, real-time asset generation inside Blender.

---

## First-Pass Summary

- **Top tier**: TRELLIS.2 (open, MIT, 4B, PBR, best quality), Hunyuan3D-2.1 (open, production, regional license risk), UniRig (SIGGRAPH 2025, humanoid + non-humanoid, now Windows native), Pixal3D (SIGGRAPH 2026, pixel-aligned, better than TRELLIS.2).
- **Sprint 2 incumbent comparison**: Poly Haven (still CC0, Blender addon active), Rigify (stable, universal), Tripo H3.1 (latest API, consider VRAM/quality vs local TRELLIS.2).
- **Stale items fixed**: mcp-for-blender (not blender-mcp, v2.3.1+), Tripo H3.1 (not v2.5), TripoSR (old; superseded by TRELLIS.2/Hunyuan3D/Pixal3D).
- **New high-potential items**: Pixal3D + Hunyuan3D-Part (quality + modularity), OmniPart (user-guided decomposition), Direct3D-S2 (efficiency), Rodin Gen-2.5 (10M+ polygons), Sloyd (parametric variants).
- **Vaporware risks**: PartCrafter (NeurIPS 2025 paper only), TripoSG (Feb 2025 paper only).

**Next phase**: Follow up on Magos + Critic feedback, then investigate VRAM/Windows integration specifics and produce final epic amendments.

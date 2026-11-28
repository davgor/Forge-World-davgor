# Animation fidelity with AI tooling: findings (Acolyte Animation, run 2, 2026-11-28)

Scope: video-to-motion, text-to-motion, in-betweening/cleanup, motion matching, physics-based animation, retargeting, facial/lip-sync, mocap data licenses.
Baseline in the epic: BVH/FBX mocap (CMU, Mixamo) plus a deterministic bpy retarget/cleanup (DM-651), and harvesting from owned games (Sprint 3).
Evidence rule: every fact marked `verified` was read on the linked primary source in this session. Anything else is `secondhand` or `unverified`.
Prior-run `findings/animation.md` was used only as a lead list. Its errors are listed in section 2b.

## 0. Summary

The biggest fidelity gain does not come from more harvesting. It comes from three gaps in the plan:

1. **No foot-contact handling.** DM-651 cleanup covers root motion, loop seams and decimation, but not foot sliding. Every AI motion source now ships contact labels or contact/IK post-processing (Kimodo, GEM-X). Without it, both mocap and generated clips will look rough.
2. **No commercially clean generated reference.** NVIDIA's 2026 SOMA stack fills this gap. Kimodo (text and constraints to motion, BVH export, CLI), GEM-X (video to motion) and MotionBricks (in-betweening) all use Apache-2.0 code and NVIDIA Open Model weights, which are "commercially usable" and give NVIDIA no claim on outputs. Most academic tools are blocked by license: SMPL/AMASS are non-commercial, GVHMR's code is non-commercial, FlowHMR's weights are non-commercial, and HY-Motion excludes the EU, UK and South Korea.
3. **No facial or lip-sync path at all.** Two cheap, scriptable options exist: Rhubarb (MIT CLI, any engine) and MetaHuman audio-driven animation (UE 5.6+, Python-automatable).

## 1. Top picks (ranked)

| # | Tool | Verdict | Epic change |
|---|---|---|---|
| 1 | Foot-contact detection + foot-lock IK inside `artis-anim-cleanup` (pattern from Kimodo `foot_contacts` / GEM-X Contact-IK) | **ADOPT** | Amend **DM-651** (scope + tests below) |
| 2 | **NVIDIA Kimodo** (text/constraint → motion, `kimodo_gen --bvh`) | **TRIAL** | **NEW ticket A** (Sprint 2, optional, after DM-645/647/651); add a Kimodo line to **DM-645** investigation |
| 3 | **Rhubarb Lip Sync** (CLI audio → mouth cues, MIT) | **ADOPT** | **NEW ticket B** (facial/lip-sync, Sprint 2 or a Sprint 4) |
| 4 | **MetaHuman Animator audio-driven animation** (UE 5.6+, Python batch) | **ADOPT** (Unreal only) | **NEW ticket B**; it runs through the official editor connection from **DM-649** |
| 5 | **UE IK Retargeter Python batch** (`IKRetargetBatchOperation.duplicate_and_retarget`, `auto_map_chains(FUZZY)`) | **ADOPT** (Unreal side) | Amend **DM-651**/**DM-649**: Unreal-side retarget through official editor Python, used to cross-check the bpy retarget |
| 6 | **NVIDIA GEM-X** (monocular video → SOMA motion, commercial weights) | **TRIAL** | **NEW ticket C** (video-to-motion spike, fold into DM-645 as optional item) |
| 7 | **MetaHuman Animator Markerless Motion Capture plugin** (UE 5.8, Experimental, Windows) | **TRIAL** | **NEW ticket C** (compare against GEM-X) |
| 8 | **DeepMotion Animate 3D REST API** (cloud video → FBX/BVH; npm + PyPI SDK) | **TRIAL** (cloud fallback, Mac-friendly) | **NEW ticket C** (third contender; fits the npm-first Capabilities installer) |
| 9 | **NVIDIA MotionBricks** (real-time in-betweening, TensorRT, Windows tested) | WATCH | none now; revisit when an engine plugin or BVH export exists |
| 10 | NVIDIA ARDY (real-time controllable generation) | WATCH | none; it depends on gated Meta Llama-3-8B |
| 11 | Audio2Face-3D (SDK MIT, models NVIDIA Open Model) | WATCH | UE plugin only goes up to 5.6; revisit for UE 5.8 / Unity |
| 12 | Cascadeur 2026 (AI in-betweening, AutoPhysics) | WATCH | GUI must be running; AI tools are not cleanly scriptable |
| 13 | Move API (cloud, GraphQL, $0.012/s s1) | WATCH | cheaper alternative to #8; output formats not verified |
| 14 | FreeMoCap (AGPL-3.0, multi-camera) | WATCH | needs a calibrated multi-camera rig; GUI-first |
| R | HY-Motion 1.0, FlowHMR, GVHMR, WHAM/4D-Humans (SMPL), MDM/MoMask (HumanML3D/SMPL), AMASS, LAFAN1 | **REJECT** for shippable or reference use in DM | Add to a license deny-list in **DM-645**/runbook (section 1.5) |

### 1.1 Amend DM-651 (ADOPT): foot contacts and foot lock

Add to `skills/artis-anim-cleanup/` scope:
- **Contact detection:** a foot/toe is in contact when its height is under a threshold and its horizontal speed is under a threshold, smoothed with a minimum run length. This is a pure-Python helper.
- **Foot-lock IK:** during each contact run, pin the foot target to its mean contact position. Solve with two-bone IK (Rigify leg IK) and blend in/out over 2–4 frames.
- **Pass-through contacts:** if the source supplies contact labels (Kimodo NPZ `foot_contacts`, GEM-X postprocess), use them instead of detection.
- **Report:** a foot-sliding metric before and after (mm per contact frame) in the mapping report.

Tests (format: startingCondition / action / expectedResult / verificationMethod):
- T1: synthetic foot curve with 3 cm drift inside a 20-frame planted window / run contact detection and foot lock (pure math) / window detected within ±1 frame; drift ≤ 2 mm after lock / `unittest`.
- T2: synthetic swing phase (foot moving, above threshold) / run detection / no contact flagged / `unittest`.
- T3: the bundled CMU walk BVH retargeted onto Rigify, headless / run cleanup / reported foot-slide metric drops and the loop-seam test still passes / `tests/smoke_retarget.py` output in evidence.

### 1.2 NEW ticket A (TRIAL): "Register Kimodo as an optional motion-generation capability and add the `artis-motion-gen` skill"

- **Sprint:** 2, optional. Depends on DM-645 (pins), DM-647 (uv tool / archive installer) and DM-651 (retarget/cleanup).
- **Scope:**
  - DM-645 records the Kimodo install route on the GPU machine: native venv vs the repo's Docker compose vs WSL2. The repo says "developed on Linux, though Windows should work especially if using Docker". It also builds a C++ `MotionCorrection` extension, so record the compiler/CMake needs.
  - DM-645 also records the pinned commit, model `Kimodo-SOMA-RP-v1.2`, and peak VRAM with and without `TEXT_ENCODER_DEVICE=cpu`. The README says about 17 GB fully on GPU and under 3 GB with the CPU text encoder, so the CPU encoder is mandatory on a 12 GB card.
  - Capability descriptor: uv tool from a pinned git commit, or Docker. Models download from Hugging Face on first use, into an app-owned cache. The text encoder uses the **gated Meta-Llama-3-8B-Instruct**, so the person must accept Meta's license on Hugging Face and give the app an HF token. Store it like the Tripo key (DM-648 pattern) and never put it in chat.
  - **Model allowlist:** SOMA-RP/SEED models only. `Kimodo-SMPLX-RP-v1` is under the NVIDIA **R&D** model license and is excluded.
  - Skill `artis-motion-gen`:
    - prompt (optional constraints JSON) → `kimodo_gen "<prompt>" --duration N --seed S --bvh --bvh_standard_tpose --output <dir>/<stem>`
    - → add SOMA 77-joint names to the DM-651 canonical bone dictionary → `artis-rig-retarget` → `artis-anim-cleanup` using the NPZ `foot_contacts`
  - Provenance manifest entry: `generated: {model, version, seed, prompt, constraints}`.
  - Quarantine rule: if constraints are sampled from `reference_corpus/` clips, the output is corpus-derived and stays quarantined (DM-657).
- **Tests:**
  - T1: capability installed on GPU machine, `TEXT_ENCODER_DEVICE=cpu` / `kimodo_gen "A person walks forward." --duration 4 --seed 7 --bvh --bvh_standard_tpose` / exit 0, BVH and NPZ written, peak VRAM < 8 GB / command log plus an `nvidia-smi` sample in evidence.
  - T2: SOMA 77 BVH joint-name fixture / run pure bone matcher / every required canonical bone mapped, none ambiguous / `unittest`.
  - T3: generated BVH / headless retarget onto Rigify then cleanup / frame count = 4 s × fps, no NaN, foot-slide metric reported / smoke output.
  - T4: skill config requests `Kimodo-SMPLX-RP-v1` / run skill preflight / refused with a license message / `unittest` on allowlist.

### 1.3 NEW ticket B (ADOPT): "Lip-sync and facial animation: Rhubarb CLI for any engine, MetaHuman audio-driven animation for Unreal"

- **Sprint:** 2 (after DM-647/DM-649), or a new Sprint 4 if Sprint 2 is full.
- **Scope:**
  - Rhubarb capability: an archive download of the pinned GitHub release v1.14.0 with SHA-256. Command: `rhubarb -f json -r phonetic|pocketSphinx -o cues.json voice.wav`.
  - bpy helper that maps mouth cues A–H/X to shape keys or pose-library poses on the Artis character.
  - Engine-agnostic JSON stays next to the clip, so Godot, Unity and web engines can consume it.
  - Unreal: an editor Python script (official connection) creates a MetaHuman Performance from a SoundWave (input type Audio) and processes it. It exports an Animation Sequence through the documented batch/Python automation. Mouth-only process mask is optional for layering.
- **Tests:**
  - T1: 5 s English WAV fixture / `rhubarb -f json` / JSON has `mouthCues` covering 0–5 s, exit 0 / CLI output in evidence.
  - T2: cues fixture / bpy helper headless on a test head with 9 shape keys / keyframes only on the mapped keys, at cue times ±1 frame / `unittest` + smoke.
  - T3: UE 5.8 project with the MetaHuman Animator plugin and a SoundWave / run the batch script through `UnrealEditor.exe` / an AnimSequence asset exists and is non-empty / editor log + asset listing.

### 1.4 NEW ticket C (TRIAL, spike): "Video-to-motion spike: GEM-X vs MetaHuman Markerless Mocap vs DeepMotion API"

- **Sprint:** 2 optional investigation (with DM-645) or Sprint 3. Output: a decision record.
- **Scope:**
  - Run the same 10 s single-person phone clip, recorded by the person (not game footage), through three routes:
    - **GEM-X:** `gem-infer motion-video --task body --postprocess --camera-mode static`, then convert SOMA to BVH (path to be found; it is not documented on the pages read)
    - **MetaHuman Animator Markerless Motion Capture** in UE 5.8, then IK-retarget to the project rig
    - **DeepMotion Animate 3D API**, BVH output
  - Record: install route, VRAM, wall time, cost, output format, foot-slide metric from DM-651, and a turnaround render.
  - Pick at most one route to become a capability.
- **Tests:**
  - T1: clip fixture / GEM-X CLI on GPU machine / motion file produced; peak VRAM recorded (the model card lists A100 80 GB as the hardware requirement, so 12–16 GB is unproven) / log.
  - T2: same clip / MetaHuman markerless processing via editor Python / AnimSequence produced / editor log.
  - T3: same clip / DeepMotion API job via SDK / BVH downloaded; credits used recorded / API log.
  - T4: all three outputs / DM-651 retarget + cleanup / turnaround renders + foot-slide metrics in the decision record / reviewer reads the record.

### 1.5 License deny-list to put in DM-645 / runbook (ADOPT as a guard)

| Source | Status for DM projects | Evidence |
|---|---|---|
| SMPL / SMPL-H / SMPL-X body models | Non-commercial; "production of other artefacts for commercial purposes" prohibited; commercial via Meshcapade | smpl.is.tue.mpg.de/modellicense.html |
| AMASS (and derived HumanML3D-trained models) | Non-commercial scientific research only | amass.is.tue.mpg.de/license.html |
| LAFAN1 | CC BY-NC-ND 4.0 | GitHub license.txt |
| GVHMR code | Research/non-profit only; derivatives must be open source and non-commercial | GitHub LICENSE |
| FlowHMR weights | Non-commercial educational/research/non-profit | HF model card |
| HY-Motion 1.0 | Excludes EU, UK, South Korea; >1M MAU needs a Tencent license | License.txt |
| Kimodo-SMPLX-RP-v1 | NVIDIA internal scientific R&D model license | Kimodo README |
| **OK:** CMU mocap | "free for all uses… You may include this data in commercially-sold products" | mocap.cs.cmu.edu |
| **OK:** 100STYLE | CC-BY-4.0 | Zenodo record 8127870 |
| **OK with care:** NVIDIA Open Model License models (Kimodo-SOMA, GEM-X, MotionBricks, ARDY, Audio2Face-3D) | "Models are commercially usable"; "NVIDIA claims no ownership rights in outputs"; terminates if guardrails are bypassed | nvidia.com open-model-license |
| BONES-SEED | Gated; "open for academic research and qualifying startups" | secondhand (license page returned HTTP 500) |
| Mixamo | `unverified` this run | — |

## 2. Stale or wrong items in the current epic

### 2a. Epic items

1. **DM-651 cleanup has no foot-contact/foot-lock step.** This is a gap rather than a stale item. In-scope cleanup is root motion, loop seam and decimation only (epic-digest lines 502–503). Current AI motion tools treat contact cleanup as standard output: Kimodo NPZ `foot_contacts` and a default foot-skate post-process; GEM-X `--postprocess` Contact/IK correction, with EMDB-2 foot sliding reported at 4.22 mm. Fix: section 1.1.
2. **The epic has no facial/lip-sync coverage** even though the Artis outcome is "rigged, animated" characters in Unreal and Unity. Official Unreal audio-to-face is Python-automatable since UE 5.6. Fix: section 1.3.
3. **"Rough AI animation improved with concrete examples" motivation (digest line 13)** has a cleaner first step than harvest: Kimodo constraints (full-body keyframes, end-effectors, 2D paths) let examples steer generation without training. This does not reopen the non-goal "training models on the corpus". Corpus-sampled constraints keep the output quarantined.
4. **UE version context:** Epic docs now default to "Unreal Engine 5.9 Documentation", and UE 5.9 is in **Preview 2** (forum and Epic X post, Nov 2026). The epic's 5.8 pin is still right (5.9 is not GA). DM-645 should note that 5.9 animation changes are pending and keep 5.8.
5. **DM-637 c7 (CMU BVH walk in both engines)** stands. The CMU license was verified today as commercial-OK. The only Mixamo terms in the plan are `unverified` this run; DM-645 should record them.
6. **UniRig optional via WSL2 (DM-652)**: out of my scope. Not re-verified.

### 2b. Wrong claims in the prior run's `findings/animation.md` (do not carry forward)

| Prior claim | What the primary source says |
|---|---|
| GVHMR "archived, last commit ~2y ago", "license not stated (infer permissive)" | Not archived, pushed 2026-09-15, 2,330 stars; LICENSE is non-commercial research only |
| Expy-Kit "not found in 2026, skip" | `pKrime/Expy-Kit` exists: 443 stars, last release v0.5.2 (2022-08-16), pushed 2025-12-17 |
| HY-Motion "Windows/Linux, output licensing unclear" | Territory clause excludes EU/UK/South Korea, and use of Output outside the Territory is prohibited; VRAM 26 GB (1.0B) / 24 GB (Lite) |
| AMASS "non-commercial flag is for direct distribution only" | License is non-commercial scientific research only |
| LAFAN1 "likely CC-BY" | CC BY-NC-ND 4.0 |
| 100STYLE "CC-BY-NC" | Zenodo: CC-BY-4.0 |
| Cascadeur "perpetual €199" | Indie $96/yr or $19/mo, Pro $396/yr or $49/mo; yearly plans become perpetual after one year; Free exports only `.casc` |
| Audio2Face-3D "Apache-2.0" | SDK MIT, training framework Apache, models NVIDIA Open Model, Audio2Emotion custom (use only with A2F); UE plugin v2.5 covers UE 5.5/5.6 only |
| MetaHuman docs at `docs.metahumansdk.io` | That is a third-party SDK, not Epic. Epic docs live at dev.epicgames.com/documentation/metahuman |
| Rhubarb "active 2026" | Latest release v1.14.0 on 2025-04-03 (repo pushed 2026-06-16) |
| Kimodo "GPU 24+ GB recommended" | ~17 GB fully on GPU, <3 GB with `TEXT_ENCODER_DEVICE=cpu` |
| `hymotion-local`, Neural Motion Retargeting | Not opened this run: `unverified` (section 4) |

## 3. Evidence table

All rows `verified` unless the Confidence cell says otherwise. "Stars" are as seen today.

| Name + URL | What it does | Agent surface | License | Maintenance seen | Platform / HW | Cost | Fit | Risks | Confidence |
|---|---|---|---|---|---|---|---|---|---|
| Kimodo https://github.com/nv-tlabs/kimodo | Text + kinematic constraints (keyframes, end-effectors, 2D paths) → human motion; foot-skate post-process; benchmark | CLI `kimodo_gen`, `kimodo_convert` (NPZ/AMASS/SOMA BVH/G1 CSV), Python API, local web demo | Code Apache-2.0; SOMA/G1 models NVIDIA Open Model; SMPLX model NVIDIA R&D (non-commercial); text encoder = LLM2Vec (MIT) over **gated meta-llama/Meta-Llama-3-8B-Instruct** (Meta Llama 3 license, HF token needed) | 4,437 stars; news 2026-10-15 (v1.2 models); initial release 2026-03-16 | Linux-first; Windows "should work especially with Docker"; ~17 GB VRAM, <3 GB with CPU text encoder; builds C++ ext | Free | NEW ticket A; DM-651 input | Windows build friction; Llama 3 gate + license acceptance by the person; training data (Bones Rigplay 1) proprietary; output skeleton SOMA 77 needs mapping | verified (README, CLI docs https://research.nvidia.com/labs/sil/projects/kimodo/docs/user_guide/cli.html, install docs https://research.nvidia.com/labs/sil/projects/kimodo/docs/getting_started/installation.html, ATTRIBUTIONS.MD) |
| NVIDIA Open Model License https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/ | License for Kimodo/GEM-X/MotionBricks/ARDY/A2F weights | — | "Models are commercially usable"; no NVIDIA ownership of outputs; terminates on guardrail bypass or patent suit; NVIDIA may update | — | — | — | Legal basis for picks 2, 6, 9 | Unilateral updates; indemnity clause | verified |
| GEM-X https://github.com/NVlabs/GEM-X | Monocular video → world-space SOMA body motion; hand pose; Contact/IK postprocess | CLI `gem-infer motion-video`, `gem-render`, Python | Code Apache-2.0 (+OpenMDW-1.1 file exceptions); weights NVIDIA Open Model, "ready for commercial use" (https://huggingface.co/nvidia/GEM-X) | 673 stars; HF/GitHub release 10/30/2026; news 2026-10-21 | Model card lists Linux/Windows/macOS; hardware requirement listed "A100 80GB"; rendering needs Linux x86 | Free | NEW ticket C | Consumer-GPU VRAM unproven; SOMA→BVH path not documented on pages read; YOLOX/ViTPose detector licenses `unverified` | verified |
| SOMA-X https://github.com/NVlabs/SOMA-X | Unified parametric body (SOMA) with MHR/Anny/SMPL interop; USD/NPZ I/O | Python `pip install py-soma-x` | Apache-2.0; SMPL/MANO backends need user-supplied licensed files | 915 stars | CPU/GPU (Warp) | Free | Skeleton for Kimodo/GEM-X/MotionBricks | Do not enable SMPL backends | verified |
| MotionBricks https://github.com/NVlabs/motionbricks | Real-time generative in-betweening from 4 context poses to 1–4 target poses; "Smart Primitives" | Python runtime (uv), ONNX models, demo apps/editors | Apache-2.0 (badge); weights NVIDIA Open Model Agreement | 1.8k stars; 2 commits on main | TensorRT, NVIDIA GPU; demos tested Windows + Linux on RTX 4090 | Free | WATCH: in-betweening for DM-651 cleanup gaps, runtime locomotion | No BVH/engine export documented; UE demo not released | verified (+ project page https://nvlabs.github.io/motionbricks/) |
| ARDY https://github.com/nv-tlabs/ardy | Real-time autoregressive text/constraint motion generation | Python, local web demo | Code Apache-2.0; weights NVIDIA Open Model | 1.1k stars; models 2026-07-10 / 2026-10-15 | Tested Ubuntu 22.04 RTX 4090; optional TensorRT | Free | WATCH | Requires gated Meta-Llama-3-8B-Instruct (Meta license) | verified |
| HY-Motion 1.0 https://github.com/Tencent-Hunyuan/HY-Motion-1.0 | Text → 3D human motion (1.0B DiT flow matching) | `local_infer.py` batch CLI, Gradio | Tencent HY-Motion 1.0 Community License: excludes EU/UK/South Korea, >1M MAU needs license | 2,691 stars; released 2025-12-30; SSAE 2026-01-29 | 26 GB (1.0B) / 24 GB (Lite) min VRAM; no loops/in-place/non-humanoid | Free | REJECT | Territory clause; VRAM over the person's card; SMPL-H pipeline | verified (License.txt) |
| FlowHMR https://github.com/flowhmr/flowhmr | Video → physically plausible motion (flow matching + GRPO with physics reward) | CLI, local web demo, HF Space; NPZ/FBX | Code Apache-2.0; **weights non-commercial** (https://huggingface.co/fafsaf1/flowhmr-0.46B) | 930 stars; news 2026-11-22 | 12+ GB VRAM per HY-Motion README; needs SAM 3D Body + SMPL-H; full pipeline Isaac Gym | Free (NC) | REJECT | NC weights, SMPL-H, SAM license | verified |
| GVHMR https://github.com/zju3dv/GVHMR | Monocular world-grounded human motion recovery | Python scripts | Custom: research/non-profit only | 2,330 stars; pushed 2026-09-15 | CUDA | Free (NC) | REJECT | Non-commercial; SMPL | verified (LICENSE) |
| WHAM https://github.com/yohanshin/WHAM | Video → world-grounded SMPL motion | Python | MIT code; SMPL body model non-commercial | 1,184 stars; pushed 2024-04-18 | CUDA | Free | REJECT | SMPL dependency | verified (API metadata) |
| 4D-Humans https://github.com/shubham-goel/4D-Humans | HMR 2.0 tracking → SMPL | Python | MIT code; SMPL non-commercial | 1,746 stars; pushed 2026-02-07 | CUDA | Free | REJECT | SMPL dependency | verified (API metadata) |
| SAM 3D Body https://github.com/facebookresearch/sam-3d-body | Single-image full-body mesh recovery on MHR | Python demo | "SAM License" (terms not read) | 3,779 stars; checkpoints 11/19/2025 | GPU | Free (gated checkpoints) | Dependency of FlowHMR only | License terms `unverified` | verified (README) |
| SMPL license https://smpl.is.tue.mpg.de/modellicense.html | Body model terms | — | Non-commercial; commercial via Meshcapade | — | — | — | Deny-list | Contaminates many repos | verified |
| FreeMoCap https://github.com/freemocap/freemocap | Multi-camera markerless mocap | GUI (`freemocap`), pip package, Python server (dev branch) | AGPL-3.0 | 10.9k stars; v2.0.0-alpha.26 on 2026-11-11 | Win/Linux CUDA, macOS CPU | Free | WATCH | Needs calibrated multi-cam rig; AGPL if linked | verified |
| MetaHuman audio-driven animation https://dev.epicgames.com/documentation/en-us/metahuman/audio-driven-animation | Audio → MetaHuman facial animation (head movement, blinks, mood, mouth-only mask); export AnimSequence | Editor; batch in Content Browser; Python/Blueprint automation (https://dev.epicgames.com/documentation/metahuman/scripting-and-automating-metahuman-animator-in-unreal-engine) | Unreal/MetaHuman terms (not re-read) | Docs current (UE 5.6+) | UE 5.6+; MetaHuman Animator plugin | Free | NEW ticket B (Unreal) | Unreal + MetaHuman face rig only | verified |
| MetaHuman Animator Markerless Motion Capture plugin https://www.metahuman.com/news/metahuman-5-8-is-now-available | Single-camera body animation (Meshcapade tech) | Editor + MetaHuman Animator Python automation | Fab/MetaHuman terms (not read) | Experimental in MetaHuman 5.8 | Windows (Fab) | Free (secondhand: CG Channel) | NEW ticket C | Experimental; MetaHuman skeleton → needs IK retarget | verified (news page); price secondhand |
| UE IK Retargeter Python https://dev.epicgames.com/documentation/unreal-engine/using-python-to-create-and-edit-ik-retargeter-assets-in-unreal-engine | Create/edit retargeters, `auto_map_chains(FUZZY)`, `IKRetargetBatchOperation.duplicate_and_retarget` / `run_batch_retarget` | Editor Python (official connection) | Unreal EULA | Docs now labelled UE 5.9 | Unreal Editor | Free | Amend DM-651/DM-649 | Needs IK Rigs for each skeleton | verified (+ https://dev.epicgames.com/documentation/en-us/unreal-engine/python-api/class/IKRetargetBatchOperation) |
| UE Motion Matching (Pose Search) https://dev.epicgames.com/documentation/en-us/unreal-engine/motion-matching-in-unreal-engine | Motion Matching AnimBP node via the Pose Search plugin | Editor assets; Python for asset creation `unverified` | Unreal EULA | Docs current | Unreal | Free | Context only (runtime, not Artis scope) | — | verified |
| Rhubarb Lip Sync https://github.com/DanielSWolf/rhubarb-lip-sync | Audio → mouth cues (Preston Blair A–H/X) | CLI; TSV/XML/JSON/.dat; recognizers pocketSphinx (English) / phonetic | MIT; output belongs to the user | 2,821 stars; v1.14.0 2025-04-03; pushed 2026-06-16 | Windows/macOS/Linux | Free | NEW ticket B | 2D-style cues; needs mapping to shape keys | verified (LICENSE.md, README.adoc) |
| Audio2Face-3D https://github.com/NVIDIA/Audio2Face-3D | Audio → 3D face (mesh, joints, blendshapes) + emotion | C++ SDK, Maya plugin, UE5 plugin, NIM (gRPC) | SDK MIT; training framework Apache; models NVIDIA Open Model; Audio2Emotion custom; NIM NVIDIA SLA | 588 stars, 1 commit (hub repo) | UE plugin v2.5 for UE 5.5/5.6; GPU with CPU fallback | Free | WATCH | No UE 5.8 / Unity / Blender plugin listed; SDK needs a C++ build | verified |
| DeepMotion Animate 3D REST API https://github.com/DeepMotion/Animate-3D-REST-API | Cloud video → FBX/BVH/MP4 animation; face and hand tracking params; multi-person (experimental) | REST; `pip install dm-animate3d-api`; `npm install dm-animate3d-api` | Proprietary service | Changelog to "Alpha v2.0.0" | Cloud; any OS | Credits (pricing `unverified`) | NEW ticket C | Uploads video to a third party; alpha API | verified (README) |
| Move API https://developers.move.ai/docs/pricing/ | Cloud single/multi-camera mocap (s1/s2/m1/m2) | GraphQL API | Proprietary | Docs current | Cloud | s1 $0.012/s, s2 $0.024/s, m1 $0.024/s/cam, m2 $0.043/s/cam; min $0.10/job | WATCH | Output formats and SDKs `unverified` | verified (pricing page) |
| Rokoko Vision 3.0 https://www.rokoko.com/products/vision | Single-video AI mocap, edit in Rokoko Studio, export FBX/BVH | Web upload (Rokoko Create); no public API found | Proprietary | Vision 3.0 current | Cloud | Starter free: 30 s/month Vision, FBX export | Manual source only | GUI/web only | verified (product page); "no API" is an absence, `unverified` |
| Rokoko Studio Live for Blender https://github.com/Rokoko/rokoko-studio-live-blender | Live mocap + retargeting panel in Blender | Blender add-on (bpy) | LGPL-3.0 | 529 stars; pushed 2026-11-12 | Blender; T-pose target required | Free | Reference for DM-651 bone mapping | Rokoko account requirement `unverified` | verified |
| Expy-Kit https://github.com/pKrime/Expy-Kit | Blender rig conversion/retarget helpers | Blender add-on | `unverified` | 443 stars; v0.5.2 2022-08-16; pushed 2025-12-17 | Blender | Free | Reference only | Stale releases | verified (API metadata) |
| Cascadeur https://cascadeur.com/help/tools/animation_tools/python_scripting_in_cascadeur | Keyframe animation with AutoPosing, AutoPhysics, AI in-betweening | `csc` Python API; `cascadeur.exe --run-script`; community MCP https://github.com/ysk424/cascadeur-mcp (2 stars, needs running GUI) | Proprietary; Free exports only `.casc`; Indie $96/yr, Pro $396/yr (https://cascadeur.com/plans) | Active | Windows/macOS (`unverified` for Linux) | Paid for export | WATCH | AI tools not cleanly scriptable (per cascadeur-mcp roadmap); GUI must run | verified |
| ProtoMotions https://github.com/NVlabs/ProtoMotions | Physics-simulated character training; imports Kimodo output | Python | Apache-2.0 | 2,521 stars; pushed 2026-11-10 | Linux/Isaac-class sim | Free | Out of scope (training) | Heavy setup | verified (API metadata) |
| MDM https://github.com/GuyTevet/motion-diffusion-model | Text → motion diffusion (2022 baseline) | Python | MIT code; HumanML3D/SMPL data NC | 4,159 stars; pushed 2025-10-01 | CUDA | Free | REJECT (superseded, NC data) | — | verified (API metadata) |
| MoMask https://github.com/EricGuo5513/momask-codes | Masked token text → motion | Python | MIT code; HumanML3D NC | 1,358 stars; pushed 2024-09-13 | CUDA | Free | REJECT | — | verified (API metadata) |
| Motion-Matching (orangeduck) https://github.com/orangeduck/Motion-Matching | Reference motion matching implementation | C++ / Python | MIT | 948 stars; pushed 2025-02-06 | — | Free | Context (runtime) | — | verified (API metadata) |
| MotionMatching for Unity https://github.com/JLPM22/MotionMatching | Community Unity motion matching (Unity has no official one) | Unity package | MIT | 614 stars; pushed 2026-04-24 | Unity | Free | Context for Unity projects | Community-maintained | verified (API metadata) |
| CMU Mocap http://mocap.cs.cmu.edu/ | BVH/ASF mocap clip library | Files | "free for all uses"; commercial products allowed (FAQ) | Live | — | Free | DM-651 / DM-637 c7 | Dated capture quality, foot skate | verified |
| 100STYLE https://zenodo.org/records/8127870 | Stylised locomotion mocap | Files | CC-BY-4.0 | Zenodo v1 | — | Free | Allowed reference source | Attribution required | verified (Zenodo API) |
| LAFAN1 https://github.com/ubisoft/ubisoft-laforge-animation-dataset | Ubisoft locomotion/in-betweening mocap | Files | CC BY-NC-ND 4.0 | pushed 2022-09-10 | — | Free (NC) | Deny-list | NC + no derivatives | verified (license.txt) |
| AMASS https://amass.is.tue.mpg.de/license.html | Unified SMPL mocap archive | Files | Non-commercial research | — | — | Free (NC) | Deny-list | — | verified |
| BONES-SEED https://huggingface.co/datasets/bones-studio/seed | 142,220 annotated mocap clips (SOMA/G1/BVH) | Files (gated) | "other"; academic + qualifying startups | 19K downloads | — | Free (gated) | WATCH | Terms unclear for the person | secondhand (license page HTTP 500; bones.studio snippet) |

## 4. Leads not verified (do not cite without opening)

- `rottenvia/hymotion-local` (12 GB HY-Motion wrapper) and Neural Motion Retargeting `Seungtae451/neural_motion_re-targeting`: prior-run leads, not opened. HY-Motion's territory clause would carry over to the wrapper anyway.
- Kimodo text encoder: **resolved and verified**. It needs gated Meta-Llama-3-8B-Instruct (install docs). The exact Meta Llama 3 license terms were not re-read this run.
- SOMA 77 → BVH conversion for GEM-X outputs (`kimodo_convert` handles Kimodo NPZ; GEM `.pt` path unknown). Check SOMA-X `docs/tools.md`.
- OpenRigLogic / DNA under MIT (MetaHuman 5.8 news): may let MetaHuman face rigs run outside Unreal. Not opened.
- MetaHuman Markerless plugin price, license and custom-character support: CG Channel (2026-06-18) and an Epic community tutorial, secondhand.
- Mixamo terms of use; Bandai Namco Research motion dataset license; Motion-X license: not opened this run.
- Unity 6.x animation roadmap (new animation system, any official motion matching): only a 2025 forum post seen in search.
- UE 5.9 animation changes (Preview 2): not read.
- Uthana, SayMotion (DeepMotion text-to-motion REST API), Plask, RADiCAL status: search snippets only.
- Environment-aware Motion Matching (UPC-ViRVIG, SIGGRAPH Asia 2025) and `Nekuzaky/kinema-motion-matching` (Unity 6000.3+, MIT): snippets only.

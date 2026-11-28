# Content tooling: audio, 2D, textures, VFX, levels/PCG, narrative, localization

Owner: Acolyte Content (stand-in research slot, run 2, 2026-11-28). Scope: agent-drivable content tooling for the game dev epic
`ep_01m7h1qbqx5r4c5dr6np335310` (saved revision 3, DM-636..DM-660).

**How to read this file.** Every source in section 3 was opened this session unless the entry says `secondhand` or `unverified`.
GitHub release dates are copied as the page showed them. GitHub left out the year on most of them, so this file does not add one.
Star counts are as displayed on 2026-11-28. Prior-run file `../gamedev-tooling-2026-11-28/findings/content-tools.md` was used
for leads only; section 2b lists its claims that the primary sources contradict.

**Placement verdict up front.** The saved epic is about skills injection, a 3D/animation agent (Artis) and animation harvest. Almost
nothing in my scope belongs inside it. I recommend a **sibling epic, "Game content toolchain: audio, 2D, narrative and localization"**,
that depends on Capabilities like Sprint 2 does. Only three small amendments touch the current epic (DM-646, DM-648, DM-650; see 1b).

---

## 1. Top picks (ranked) and where they land

### 1a. Ranked picks

| # | Tool | Verdict | Lands in | Why (one line) |
|---|---|---|---|---|
| 1 | **Aseprite CLI + Lua** (`--batch --script --sheet --data`) | ADOPT (detect, never bundle) | Sibling epic N1/N2 | The standard pixel-art tool. Fully headless: scripts, sheet packing and JSON atlas export. The EULA forbids redistributing it, so DM only detects a copy the person already has. |
| 2 | **Ink: inklecate + inkjs** (`inkjs-compiler`, npm) | ADOPT | Sibling N1/N2 | MIT. Fits the npm-first installer. Agents can compile, play-test (`-p`) and get word-count stats as JSON (`-s`) without an engine. |
| 3 | **Yarn Spinner `ysc` 3.3.0** | ADOPT | Sibling N1/N2/N5 | MIT. `compile`, `run`, `extract --format csv` (localization), `graph --format mermaid`, `print-tree --json`. The language works in Unity, Godot and Unreal. |
| 4 | **Tiled CLI** (`--export-map`, `--evaluate` JS without UI) + **LDtk JSON schema 1.5.3** | ADOPT | Sibling N1/N2 | Agents can produce or convert levels as data and check them against a schema. Tiled's GPL covers the app only, not the maps. |
| 5 | **ACE-Step 1.5** (music; `uv run acestep-api` REST) | TRIAL (GPU machine) | Sibling N4 | MIT code **and** MIT weights. The model card says it was trained on licensed music and needs under 4 GB VRAM. It is the only commercially usable local music model I found. |
| 6 | **Kokoro-82M** (TTS, placeholder voice) | ADOPT (with espeak-ng caveat) | Sibling N4 | Apache-2.0 weights. Trap: the espeak-ng fallback is GPL-3.0-or-later. Run it as a separate process and never ship it inside the game. |
| 7 | **ElevenLabs SFX API + official MCP** | TRIAL (paid plan only) | Sibling N3, reusing the DM-648 pattern | Official MIT MCP that runs through `uvx`. SFX up to 30 s with a `loop` option. **The free plan bans commercial use and requires attribution**, so DM must check the plan before use. |
| 8 | **PixelLab remote MCP / REST v2** or **Retro Diffusion remote MCP** | TRIAL (pick one per folder) | Sibling N3 | Hosted MCPs for sprites, 8-direction characters, tilesets and animations (PixelLab also does SFX and music). PixelLab's ToS grants output ownership. Both charge per generation. |
| 9 | **jsfxr** (npm, Unlicense) | ADOPT | Sibling N1/N2 | Deterministic retro SFX from JSON parameters. Tiny, no GPU, fits npm-first. |
| 10 | **ambientCG** (CC0 PBR textures, API) | ADOPT | **Current epic, DM-650 amendment** | CC0 like Poly Haven. It fills the texture/material gap in Artis sourcing at no cost. |
| 11 | **ComfyUI + comfy-mcp (local)** | TRIAL | Sibling N4 | The general local image/audio/3D workflow engine, with an official MCP. Core is GPL-3.0 and comfy-mcp is AGPL-3.0-or-later OR commercial. The real trap is the licence of each **model** loaded, which needs an allowlist. |
| 12 | **Stable Audio Open 1.0** (local SFX) | TRIAL, conditional | Sibling N4 | Stability AI Community License: commercial use is free only with registration **and** annual revenue under US$1M. Gated download. |
| 13 | **gettext 1.0 + translate-toolkit**, optional **Crowdin CLI 5.x** | ADOPT gettext/translate-toolkit; TRIAL Crowdin | Sibling N5 | PO is native in Godot. Crowdin CLI 5 is MIT and has `--output json` built for agents but needs a Crowdin account. |
| 14 | **Material Maker 1.8 CLI** (`--export-material --target Unity\|Unreal\|Godot\|Blender`) | TRIAL | Sibling, deferred | MIT procedural PBR. A headless export exists, but authoring `.ptex` graphs by agent is unproven. |
| 15 | **FMOD Studio JS scripting / Wwise WAAPI + WwiseConsole** | WATCH | Deferred sibling ("audio middleware connections") | Both are strong scripting surfaces, but they are proprietary, need an account to download and need project registration. Revisit once an engine project actually adopts one. |
| 16 | **UE PCG framework** | WATCH | Engine Bridges (Unreal MCP) | In-engine and only reachable through the official Unreal connection. No separate tool is needed. |
| — | **MusicGen/AudioGen weights, F5-TTS weights, XTTS-v2** | **REJECT** | — | Non-commercial weight licences (CC-BY-NC 4.0, CC-BY-NC 4.0, CPML). |
| — | **EmberGen (JangaFX)** | **REJECT for agent use** | — | GUI-only: I found no CLI or scripting surface. Paid (indie tier for revenue/budget under US$1M). Trial exports may not be used commercially. |
| — | **TexturePacker CLI** | REJECT as default | — | The free Essential mode is "free for non-commercial projects only". Docker/CI use needs a special licence. Aseprite `--sheet-pack` or `free-tex-packer-core` (MIT) cover the need. |

### 1b. Amendments to the current epic (small, evidence-based)

- **DM-650 (Artis asset sourcing skill).** Add **ambientCG** (CC0, documented API) as a third source next to Poly Haven for PBR
  materials. Extend `ArtStaging/provenance.json` with `generator` and `weightsLicence` fields for any generated asset. Add a refusal rule:
  do not import output from models whose weight licence is non-commercial (CC-BY-NC, CPML) unless the folder is marked non-commercial.
  Evidence: ambientCG licence page (CC0), AudioCraft README (weights CC-BY-NC 4.0), XTTS-v2 LICENSE (CPML non-commercial "model and its outputs").
- **DM-648 (Tripo key + per-chat cap).** Word the descriptor generically: a "paid generation API capability" with a secret, a per-chat cap
  and a commercial-licence acknowledgement. The sibling epic can then register ElevenLabs, PixelLab and Retro Diffusion without a second
  convention. No scope growth inside the current epic, only naming and schema.
- **DM-646 (per-chat MCP delivery).** DM-646 currently defines the descriptor's `mcpServer` spec as "(command, args, env from the secret
  store)", which only describes local stdio servers. Add an optional **remote form (`url` + headers resolved from the secret store)**.
  PixelLab (`https://api.pixellab.ai/mcp`), Retro Diffusion (`https://mcp.retrodiffusion.ai/mcp`) and Comfy Cloud (`https://cloud.comfy.org/mcp`)
  are all remote Streamable-HTTP servers. For remote servers, DM-648's per-chat cap can only be enforced by the "thin app-owned proxy" option,
  because the hosted server never sees the overlay's remaining budget. Record that in DM-645's decision so the sibling epic does not reopen DM-646/648.

### 1c. NEW sibling epic: ticket sketches

Proposed epic: **"Game content toolchain: audio, 2D, narrative and localization"**. Entry: Capabilities epic completed. Sprint A runs on any
machine (no GPU). Sprint B needs API keys the person provides. Sprint C runs on the GPU machine.

**N1 (Sprint A): Register deterministic content CLIs as capabilities.**
Scope: npm descriptors for `inkjs` (provides `inkjs-compiler`) and `jsfxr`. Archive descriptors for `ysc` (YarnSpinner-Console release),
`inklecate` (ink release) and Tiled (release archive / AppImage). A new **"detect installed app" descriptor** for Aseprite (Steam or
direct-licence install). It never downloads or redistributes Aseprite, because the EULA bars distributing copies. Each capability is
enabled per folder and pinned.
- T1: startingCondition: clean capability folder, Windows; action: enable `ysc` for a fixture game folder; expectedResult: pinned `ysc` 3.3.0
  is extracted inside the capability folder and `ysc --version` reports 3.3.0; verificationMethod: installer unit test plus a recorded command output.
- T2: startingCondition: Aseprite not installed; action: enable the Aseprite capability; expectedResult: status is "not found, install it yourself",
  with no download attempted; verificationMethod: unit test asserting no network call and the exact status string.
- T3: startingCondition: Aseprite installed in its default Steam path; action: detect; expectedResult: path and version are recorded and
  `aseprite --batch --version` (or equivalent) runs; verificationMethod: recorded command output on the GPU machine.

**N2 (Sprint A): Content skills: `sprite-pipeline`, `level-data`, `narrative-compile`, `sfx-procedural`.**
Scope: skills shipped in the app's Skitarii/gamedev resources (not written into the person's repository) that teach agents the following:
`aseprite -b in.aseprite --sheet out.png --data out.json --sheet-pack`, plus Lua scripts via `--script`/`--script-param`.
`tiled --export-map json` and `tiled --evaluate script.js`. Validation of LDtk files against `JSON_SCHEMA.json` 1.5.3.
`inkjs-compiler` / `ysc compile` as a pre-commit check. `jsfxr` presets to WAV.
- T1: startingCondition: fixture `.ink` with a broken divert; action: agent runs the narrative-compile skill; expectedResult: non-zero exit,
  and the error names the file and line; verificationMethod: scripted run, exit code asserted.
- T2: startingCondition: fixture `.yarn` with 3 lines; action: `ysc extract --format csv`; expectedResult: CSV with 3 rows and line IDs;
  verificationMethod: row count asserted.
- T3: startingCondition: fixture `.aseprite` with 2 tags; action: sprite-pipeline export; expectedResult: PNG plus JSON whose `meta.frameTags`
  lists both tags; verificationMethod: JSON assertion (GPU machine, Aseprite owned).

**N3 (Sprint B): Paid generation APIs as capabilities (ElevenLabs, PixelLab, Retro Diffusion).**
Scope: reuse the DM-648 pattern (key in the secret store, off until enabled per folder, per-chat cap). Add a **commercial-use
acknowledgement**: ElevenLabs content made on the free plan "cannot be used for any commercial purpose" and needs attribution, and
Beta Services output is never commercial. Set `ELEVENLABS_MCP_BASE_PATH` to the project's staging folder, not the default `~/Desktop`. Every
output goes into `provenance.json` with the service, model id and plan.
- T1: startingCondition: ElevenLabs enabled, cap = 2; action: a chat requests 3 SFX; expectedResult: the third call is refused with a cap message;
  verificationMethod: unit test of the cap wrapper.
- T2: startingCondition: PixelLab enabled; action: chat launches in the folder; expectedResult: MCP config lists the remote server
  `https://api.pixellab.ai/mcp` with an Authorization header from the secret store, and the key never appears in the instructions file;
  verificationMethod: config snapshot test plus a grep of the instructions file.
- T3: startingCondition: generated SFX saved; action: inspect provenance; expectedResult: entry has service, model_id (e.g.
  `eleven_text_to_sound_v2`), plan tier and timestamp; verificationMethod: JSON schema test.

**N4 (Sprint C, GPU machine): Local generators with a weight-licence allowlist.**
Scope: ACE-Step 1.5 (REST `acestep-api`, port 8001 by default per README), Kokoro TTS and, optionally, Stable Audio Open (gated, registration
required for commercial use) as managed processes. ComfyUI + `comfy-mcp` as an optional engine. A **weight-licence allowlist** (MIT,
Apache-2.0, CC0, Stability Community with the revenue attestation) that blocks CC-BY-NC/CPML weights from being downloaded or loaded.
- T1: startingCondition: allowlist active; action: request MusicGen weights; expectedResult: refused, citing CC-BY-NC 4.0;
  verificationMethod: unit test on the allowlist.
- T2: startingCondition: ACE-Step capability running; action: agent asks for a 30 s loopable track; expectedResult: WAV/FLAC written to
  staging, and provenance records `ACE-Step/Ace-Step1.5` with licence MIT; verificationMethod: file plus provenance assertion on the GPU machine.
- T3: startingCondition: Kokoro enabled, espeak-ng absent; action: synthesize English text; expectedResult: either succeeds or reports the missing
  espeak-ng dependency clearly, and espeak-ng is never copied into the game project; verificationMethod: recorded run plus a quarantine-style path check.

**N5 (Sprint A): Localization pipeline skill.**
Scope: gettext (`msginit`, `msgmerge --update`, `msgfmt --check`) for Godot PO, translate-toolkit converters (`uv pip install translate-toolkit`),
Yarn `ysc extract` to CSV, Unreal/Unity string tables (unverified, see Leads). Crowdin CLI 5.x is optional and only enabled when the
person has a Crowdin project.
- T1: startingCondition: fixture `fr.po` with a syntax error; action: run the skill's check; expectedResult: `msgfmt --check` fails and the
  agent reports the line; verificationMethod: scripted run.
- T2: startingCondition: POT gains 2 strings; action: `msgmerge --update`; expectedResult: `fr.po` has 2 new empty entries; verificationMethod: diff assertion.

**Deferred list (not now):** FMOD/Wwise authoring connections, a Material Maker graph-authoring skill, UE PCG graph authoring (belongs to
Engine Bridges through the official Unreal MCP), EmberGen, and Chatterbox voice cloning (needs a consent policy).

---

## 2. Stale or wrong items

### 2a. Current epic (revision 3)

No content-tool pin in the epic is stale, because it pins none. These are gaps or wording issues, with evidence:

1. **Remote MCP transport not provided for.** DM-646 defines `mcpServer` as "(command, args, env from the secret store)", which covers
   stdio only. The leading 2D generators ship **remote Streamable-HTTP MCP servers** with a bearer header (PixelLab README:
   `"url": "https://api.pixellab.ai/mcp"`; Retro Diffusion MCP README: "hosted, remote MCP server — nothing to install"). This is a gap,
   not an error. See amendment 1b.
2. **No weight-licence check in provenance.** DM-650's `provenance.json` records a source licence. Generated assets also need the
   *model-weight* licence. Many popular open audio/voice models are non-commercial: AudioCraft README says "models weights … CC-BY-NC 4.0".
   The HF card for `SWivid/F5-TTS` shows `license: cc-by-nc-4.0`. XTTS-v2 LICENSE says "allows only non-commercial use of a machine
   learning model and its outputs."
3. **Outcome wording.** The outcome says DM "arms every agent it starts there for game work". The toolchain is 3D/animation only.
   Either soften the wording or point to the sibling epic. This is a wording issue, not a defect.
4. **Installer convention gap (partial).** DM-647 already says "detect an existing install first" for Blender, but it falls back to a
   portable download. Paid desktop apps the person must own (Aseprite, FMOD Studio, Wwise, TexturePacker) need a **detect-only** mode
   with no download fallback. Aseprite EULA: "You may not distribute copies of the SOFTWARE PRODUCT to third parties."

### 2b. Prior-run leads found wrong (do not carry forward)

| Prior claim (`../gamedev-tooling-2026-11-28/findings/content-tools.md`) | Primary source says |
|---|---|
| Top pick #5: "AudioCraft/MusicGen … Commercial-use AI music/SFX … MIT license" | Code MIT; **weights CC-BY-NC 4.0** (README "License" section). Not commercially usable. |
| Crowdin CLI "Proprietary CLI" | **MIT** (repo licence badge and README "licensed under the MIT License"). |
| Wwise "paid licenses ~$1500+" | Indie tier **free** for production budget under $250K; paid tiers "Starting at $8,000 US" (pricing page). |
| Tiled "GPL-2.0 (or commercial license available)" | COPYING: Tiled app/plugins GPL; libtiled, tmxrasterizer, tmxviewer **BSD-2-Clause**. No commercial licence seen. |
| Stable Audio "freemium API … free tier output not for games" | The **open weights** are under the Stability AI Community License: commercial use allowed with registration while annual revenue is under US$1M. |
| "LibreSprite … with CLI, runs headless" | Not shown on the repo/release pages I opened. Its scripting is JavaScript (V8, per v1.3 release notes), not Aseprite Lua. `unverified` |
| "Tiled + dcc-mcp-tiled … official MCP adapter (0.5.1, Sep 2026)" | Not opened; no Tiled-project source calls it official. `unverified` |
| "UE 5.9 adds PCG/MCP" | Not found. `unverified` |

---

## 3. Evidence per tool

Fields: What · Surface · License · Maintenance · Platform/HW · Cost · Fit · Risks · Confidence.

### Audio generation and voice

**ACE-Step 1.5**: https://github.com/ace-step/ACE-Step-1.5 ; model card https://huggingface.co/ACE-Step/Ace-Step1.5
- What: local text-to-music foundation model with editing (cover, repaint, vocal-to-BGM) and 50+ lyric languages (README).
- Surface: CLI (`cli.py`), REST API (`uv run acestep-api`, README: "http://localhost:8001 (API)"), Gradio UI, Windows `.bat` launchers (`start_api_server.bat`).
- License: repo **MIT**; HF card `license: mit`; card says training data includes "Professionally licensed music tracks" (vendor claim, not verifiable).
- Maintenance: 15.3k stars; latest release v0.1.8 "18 May"; README news "[2026-04-02] ACE-Step 1.5 XL (4B DiT) Released". Older repo `ace-step/ACE-Step` (Apache-2.0, 5,123 stars) announced 1.5 on 2026.01.28.
- Platform/HW: CUDA, ROCm, Intel XPU, macOS scripts in repo; card: "Runs locally with less than 4GB of VRAM"; LoRA training "1 hour on 3090 (12GB VRAM)". XL variants likely need more (unverified).
- Cost: free. Fit: sibling N4 (music). Risks: Python env weight; training-data provenance is a vendor statement; the API server binds a local port (bind to localhost).
- Confidence: verified (both URLs opened).

**Stable Audio Open 1.0 / Small**: https://huggingface.co/stabilityai/stable-audio-open-1.0 ; licence https://huggingface.co/stabilityai/stable-audio-open-1.0/blob/main/LICENSE.md ; code https://github.com/Stability-AI/stable-audio-tools
- What: text-to-audio (SFX/ambience/short music) diffusion model.
- Surface: Python (`stable-audio-tools`, MIT, 3.9k stars), `run_gradio.py`; diffusers support (HF tags).
- License: **Stability AI Community License**. Free for research and non-commercial use. Commercial use requires registering with Stability
  and terminates if "You or Your Affiliate(s) … generate more than USD $1,000,000 in annual revenue". "You own any outputs … to the extent permitted by law".
  It restricts using outputs to create or improve foundation models (sentence cut off in the fetch at "foundatio…"). Derivative-work
  distribution requires passing the licence on. Small model: HF shows gated, `license: other`; its LICENSE page did not render, so I
  assume the same licence (`secondhand`).
- Maintenance: HF 1.0 shows 22K downloads, 2.1K likes; licence file committed "over 2 years ago".
- Platform/HW: NVIDIA GPU, VRAM `unverified`. Cost: free under the threshold. Fit: sibling N4 (local SFX).
- Risks: gated download needs an HF token; revenue attestation is the person's call; AUP incorporated.
- Confidence: verified (licence text opened).

**AudioCraft (MusicGen / AudioGen)**: https://github.com/facebookresearch/audiocraft
- License: code MIT; **"models weights … CC-BY-NC 4.0"** (README). 23,982 stars. **REJECT** for shipped content. Confidence: verified.

**ElevenLabs Sound Effects API + MCP**: https://elevenlabs.io/docs/api-reference/text-to-sound-effects/convert ; https://github.com/elevenlabs/elevenlabs-mcp ; terms summary https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform ; pricing https://elevenlabs.io/pricing
- What: `POST /v1/sound-generation`; `duration_seconds` 0.5–30; `loop` boolean; `prompt_influence`; `model_id` `eleven_text_to_sound_v2` (default) or `eleven_text_to_sound_v3`. The MCP also covers TTS, voice and music tools.
- Surface: HTTP API; official MCP (MIT, 1,558 stars) run via `uvx` with `ELEVENLABS_API_KEY`; `ELEVENLABS_MCP_BASE_PATH` (default `~/Desktop`) is "the security boundary for input files".
- License/terms: "The free plan does **not** include a commercial license and cannot be used for any commercial purpose". Free-plan output
  must be attributed. "All paid plans include a commercial license, provided you're not using Beta Services". Beta Services output "cannot be used for any commercial purpose".
- Cost: free tier 10k credits/month (MCP README and pricing page); Starter "$6 per month" after a $1 first-month promo (pricing page on 2026-11-28, Black Friday banner). The plan list shows "Commercial License" from Starter up.
- Fit: sibling N3. Risks: cloud upload of prompts; credit burn (per-chat cap); plan-dependent rights must be recorded at generation time.
- Confidence: verified.

**Kokoro-82M (TTS)**: https://huggingface.co/hexgrad/Kokoro-82M ; https://github.com/hexgrad/kokoro ; espeak-ng https://github.com/espeak-ng/espeak-ng
- What: 82M-parameter TTS. v1.0 published 2025 Jan 27, "8 & 54" languages and voices (card table).
- Surface: Python library (`pip install kokoro`), no CLI of its own → needs a thin app-owned wrapper or a community server (lead).
- License: weights and code **Apache-2.0**. Training data is described as permissive, with CC-BY rows listed. **Trap:** README installs
  `espeak-ng` "for English OOD fallback and some non-English languages". espeak-ng is "GPL version 3 or later". Keep it a separate process
  and never vendor it into the game build. Generated audio is not affected by the GPL [INFERENCE: GPL governs the program, not its output].
- Maintenance: 10.4k stars (lib); 14M downloads (HF). Windows: espeak-ng `.msi` install documented.
- Cost: free. Fit: sibling N4 (placeholder VO, barks). Risks: scam sites using the name (card warns). Confidence: verified.

**Chatterbox (Resemble AI)**: https://github.com/resemble-ai/chatterbox ; https://huggingface.co/ResembleAI/chatterbox
- What: zero-shot TTS with voice cloning. Turbo 350M (English, paralinguistic tags), Nano 110M ("3x faster than realtime on 8 CPU cores"), Multilingual V3 500M (23+ languages).
- License: code MIT; HF weights `license: mit`. **Every output carries the Perth watermark** (README).
- Maintenance: 28,180 stars, but README states the "code stays public as an archive under the MIT license, with no support, updates, or paid tier". **Treat as unmaintained.**
- Verdict: WATCH (voice cloning also needs a consent policy). Confidence: verified.

**F5-TTS**: https://github.com/SWivid/F5-TTS ; https://huggingface.co/SWivid/F5-TTS. Code MIT (15,678 stars); **weights `cc-by-nc-4.0`** (Emilia dataset). REJECT. Verified.

**XTTS-v2 (Coqui)**: https://huggingface.co/coqui/XTTS-v2/blob/main/LICENSE.txt. Coqui Public Model License 1.0.0: "allows only non-commercial use of a machine learning model **and its outputs**". The licence URL `coqui.ai/cpml` now returns HTTP 404 (company site gone). REJECT. Verified.

**jsfxr**: https://github.com/chr15m/jsfxr
- What: sfxr-style procedural retro SFX in JS (presets `pickupCoin`, `laserShoot`, `explosion`, `powerUp`, `hitHurt`, `jump`, `blipSelect`, …). Sound definitions are serializable JSON, and `sfxr.toWave` produces WAV.
- Surface: npm (`npm i jsfxr`), Node API; repo ships a `sfxr-to-wav` script (contents not inspected). License: **Unlicense**. 474 stars.
- Cost: free. Fit: sibling N1/N2 (fits npm-first). Risks: none notable. Confidence: verified.

### Audio middleware

**FMOD Studio**: licensing https://www.fmod.com/licensing/faq ; scripting https://www.fmod.com/docs/2.03/studio/scripting-api-reference.html
- Surface: in-Studio **JavaScript scripting API** (modules Project.Model.Event, Bank, Parameter, MixerStrip, …; "Scripting" terminal chapter).
  The command-line build page did not render, so a `fmodstudiocl` headless build is `unverified`.
- License: per-game licence. Indie: development budget under $600k, "Free or $2,000"; Basic $6,000; Premium $18,000; **FMOD logo required** at all tiers.
  The free-indie condition (revenue under $200k) is `secondhand` (gamedeveloper.com, 5y old).
- Verdict: WATCH (proprietary, account-gated). Confidence: verified (licensing/scripting), unverified (CLI).

**Wwise**: pricing https://www.audiokinetic.com/en/wwise/pricing/ ; WAAPI https://www.audiokinetic.com/en/public-library/2025.1.12_9287/?source=SDK&id=waapi.html ; WwiseConsole `waapi-server`, `generate-soundbank` pages (2025.1.x; 2026.1.x listed in the version picker)
- Surface: **WAAPI** (WAMP/WebSocket and HTTP POST; official Python `waapi-client`, C#, C++ samples); **WwiseConsole** operations incl. `generate-soundbank`,
  `waapi-server` (search snippet: "Loads MyProject.wproj and runs a WAAPI server"), `tab-delimited-import`. The bodies of the console pages were cut off in the fetch, so exact flags are `unverified`.
- License: Indie **free**, production budget under $250K, unlimited media assets; commercial tiers "Starting at $8,000 US"; Free Trial is non-commercial and capped at 200 media assets.
- Verdict: WATCH. Confidence: verified (pricing/WAAPI), partial (CLI flags).

### 2D: sprites, pixel art, textures, atlases

**Aseprite**: CLI https://www.aseprite.org/docs/cli/ ; API https://www.aseprite.org/api/ ; repo https://github.com/aseprite/aseprite ; EULA https://github.com/aseprite/aseprite/blob/main/EULA.txt
- Surface: `-b/--batch` (no UI), `--script <file>`, `--script-param name=value` (read via `app.params`), `--shell`, `--sheet`, `--sheet-type`, `--sheet-pack`, `--data`, `--trim-sprite`, `--scale`.
  Lua API since 1.2.10 (Sprite, Layer, Cel, Tag, Tileset, Image, `json`, `WebSocket`). The `WebSocket` object means a script could open a live bridge [INFERENCE].
- License: source-available **EULA**: "You may not distribute copies of the SOFTWARE PRODUCT to third parties". Compiling from source is for "your own personal purpose". Steam copies fall under the Steam Subscriber Agreement. Output art belongs to the user (EULA ownership clause, partially read).
- Maintenance: 41.2k stars; latest release v1.3.18.6 "22 Sep". Platform: Windows/macOS/Linux. Cost: paid (price `unverified` this session).
- Fit: sibling N1/N2; best 2D pipeline anchor. Risks: DM must never bundle it; detect only. Confidence: verified.

**LibreSprite**: https://github.com/LibreSprite/LibreSprite. GPL-2.0, fork of the last GPLv2 Aseprite commit; 8.9k stars; v1.3 "02 Oct"; JavaScript (V8) scripting per release notes. CLI `unverified`. WATCH as the free fallback. Verified (repo, release).

**PixelLab**: https://www.pixellab.ai/ ; API index https://api.pixellab.ai/v2/llms.txt ; MCP https://github.com/pixellab-code/pixellab-mcp ; ToS https://www.pixellab.ai/termsofservice
- Surface: **hosted MCP** `https://api.pixellab.ai/mcp` (Bearer token; `claude mcp add pixellab … -t http`); REST v2 with OpenAPI (`/v2/openapi.json`); Python and JS SDKs.
  Endpoints include 8-rotation characters, character animations, skeleton animation, top-down/sidescroller/isometric tilesets, map objects, UI, **VFX** (`/vfx`), **music** and **sound-effects**, normal maps, background removal, `GET /balance`.
- Terms (ToS last updated 2026-10-30): "You own the copyrights to your creations, permitting usage for both commercial and non-commercial purposes". No training other models on outputs.
  "Programmatic usage is only allowed through our official API". Users must comply with **Open RAIL-M** use restrictions.
- Maintenance: MCP repo 51 stars (the repo is mostly docs; the server is hosted). Cost: credits/subscription; homepage says "Try for free, no credit card" (tiers `unverified`).
- Fit: sibling N3. Risks: cloud dependency, credit burn, RAIL-M use restrictions. Confidence: verified.

**Retro Diffusion**: https://www.retrodiffusion.ai/ ; https://github.com/Retro-Diffusion/api-examples ; https://github.com/Retro-Diffusion/retro-diffusion-mcp
- Surface: REST `https://api.retrodiffusion.ai/v2` (`X-RD-Token`, idempotency keys, free cost estimate); **hosted MCP** `https://mcp.retrodiffusion.ai/mcp` (Bearer `rdpk-…`; "33 typed tools" per api-examples README); a Claude plugin bundle; low-poly 3D endpoint too.
- Terms: terms page is JS-rendered and did not load; commercial use is `secondhand` (search snippet: terms "Last updated September 28, 2026"; third-party pages say commercial OK).
- Cost: pay-per-generation, "New accounts start with $0.50 of balance"; RD Lite flat $0.10 per image (homepage). MCP repo MIT, 9 stars, 11 commits.
- Fit: sibling N3 (alternative to PixelLab). Confidence: verified (surface/cost), secondhand (output terms).

**ComfyUI + comfy-mcp**: https://github.com/comfyanonymous/ComfyUI (redirects to Comfy-Org/ComfyUI) ; routes https://docs.comfy.org/development/comfyui-server/comms_routes ; MCP https://www.comfy.org/mcp ; https://github.com/Comfy-Org/comfy-mcp
- Surface: local HTTP `/prompt` (queue a workflow JSON), `/ws` progress, `/free`; `comfy-cli` (`pip install comfy-cli`); **comfy-mcp** (PyPI, 42 tools, beta) that shells out to `comfy --where local --json`; `--offline` disables paid API nodes.
- License: core **GPL-3.0** (149k stars; v0.46.0 "18 Nov"); comfy-mcp **AGPL-3.0-or-later OR Commercial** (382 stars). Running either as a separate process does not touch game output [INFERENCE]. **Model weights carry their own licences**, which need the allowlist.
- Platform/HW: NVIDIA GPU for most models; Comfy Desktop for Windows/macOS. Cost: free locally; Comfy Cloud MCP needs a subscription.
- Fit: sibling N4 (optional engine for pixel/texture workflows). Risks: custom-node supply chain (arbitrary Python), model licences. Confidence: verified.

**ambientCG**: licence https://docs.ambientcg.com/license/ ; API https://docs.ambientcg.com/api/. **CC0 1.0** ("even for commercial purposes, all without asking permission"). An API exists but "was built with hobbyists and educators in mind … potentially not as reliable". Fit: **DM-650 amendment**. Verified.

**Material Maker**: https://github.com/RodZill4/material-maker ; CLI https://rodzill4.github.io/material-maker/doc/command_line.html
- Surface: `material_maker --export-material --target <Blender|Godot|Unity|Unreal> -o <output_path> <input .ptex files>`. 1.8 notes: "Fixed --size parameter in command-line export", "Create output directory when it doesn't exist in command line mode", "Auto Export node". `.ptex` graphs are JSON.
- License: MIT (repo ships a `godotsteam` addon with Steam API binaries). 6,349 stars; release 1.8 "25 Oct". Cost: free. Verdict: TRIAL/deferred. Confidence: verified.

**TexturePacker**: CLI https://www.codeandweb.com/texturepacker/documentation/commandline ; licensing https://www.codeandweb.com/texturepacker/documentation/installation-and-licensing.md
- Surface: full CLI (`TexturePacker --format phaser --data out.json --sheet out.png dir`, `.tps` projects). Version 9.0.0 installers.
- License: commercial; "Essential is free for non-commercial projects only; commercial use requires a license"; Docker use "requires a special type of license". REJECT as default. Verified.

**free-tex-packer-core / -cli**: https://github.com/odrick/free-tex-packer-core (MIT, 151 stars; Node library) ; https://github.com/odrick/free-tex-packer-cli (MIT, 26 stars; needs a `.ftpp` project made in the desktop app; "custom exporter is not supported by the CLI").
Fit: an npm atlas fallback when Aseprite is absent. WATCH. Verified.

### VFX

**EmberGen (JangaFX)**: https://jangafx.com/software/embergen/ ; pricing https://jangafx.com/software/pricing ; EULA https://jangafx.com/legal/end-user-license-agreement
- Surface: GUI; no CLI/scripting found on the product or pricing page. License: commercial EULA. Indie tier for "revenue/funding under $1M USD". EmberGen indie "$300 1st year" (sale $210), permanent licence after a year of payments.
  "Trial License exports may not be used commercially". EmberGen 2.0 alpha was announced 2026-11-25 (`secondhand`, cginterest.com). REJECT for agent use. Verified.

**Niagara / Unity VFX Graph scripting**: not verified this session (see Leads). Engine-internal; belongs to Engine Bridges.

### Levels / PCG

**Tiled**: https://github.com/mapeditor/tiled ; export docs https://doc.mapeditor.org/en/stable/manual/export/ ; scripting https://doc.mapeditor.org/en/stable/manual/scripting/ ; COPYING https://raw.githubusercontent.com/mapeditor/tiled/master/COPYING
- Surface: `--export-map` / format exporters (JSON etc.); `--evaluate`/`-e script.js` runs JS **without the UI**, "scripts are able to load and save maps and tilesets", args via `tiled.scriptArguments`; Python export plugins. Linux headless needs Xvfb (Windows fine).
- License: Tiled app and plugins GPL; libtiled, tmxrasterizer and tmxviewer BSD-2-Clause. Maps you create are yours [INFERENCE: GPL doesn't cover program output].
- Maintenance: 13.1k stars; v1.12.2 "27 May"; signed Windows installers (SignPath). Cost: free. Fit: sibling N1/N2. Confidence: verified.

**LDtk**: https://github.com/deepnight/ldtk ; JSON docs https://ldtk.io/json/. MIT, 5.0k stars, release 1.5.3 (date shown "15 Jan", year not shown). Publishes `JSON_SCHEMA.json` 1.5.3. No CLI: an agent edits and validates JSON directly. Electron app. Fit: sibling N2 (`level-data`). Verified.

**WaveFunctionCollapse (reference)**: https://github.com/mxgmn/WaveFunctionCollapse. **MIT** (LICENSE file), 25.6k stars, C# (`dotnet run`), many ports listed. Use: an algorithm reference inside a `level-data` skill, not a capability. Verified.

**Unreal PCG framework**: https://dev.epicgames.com/documentation/en-us/unreal-engine/procedural-content-generation-overview?application_version=5.7. In-editor graph framework with C++ API (`UPCGData`) and Blueprint nodes. "Production ready" roadmap card exists (`secondhand`: productboard page did not render; search snippet "Posted on August 2025"). Agent reach is only through the official Unreal MCP/editor Python [INFERENCE]. WATCH → Engine Bridges.

### Narrative

**Ink / inklecate / inkjs**: https://github.com/inkle/ink ; https://github.com/y-lohse/inkjs
- Surface: `inklecate` CLI compiler/player (`-p` play mode); **inkjs** npm package with a global `inkjs-compiler` (`-p` play, `-s` "Print stats about story including word count in JSON format"); C# and JS runtimes; Unity integration.
- License: MIT (both). Maintenance: ink 5,097 stars, v1.2.1 "05 May"; inkjs 674 stars. Note: inklecate JSON output has a BOM (inkjs README). Fit: sibling N1/N2. Verified.

**Yarn Spinner + ysc**: https://github.com/YarnSpinnerTool/YarnSpinner ; https://github.com/YarnSpinnerTool/YarnSpinner-Console
- Surface: `ysc compile`, `run --auto-advance`, `extract --format csv|xlsx`, `graph --format dot|mermaid`, `tag`, `print-tree --json`, `print-tokens --json`, `list-sources`, `create-proj`.
- License: MIT (both). Maintenance: core 2.9k stars, v3.3.0 "17 Nov"; ysc 31 stars, 3.3.0 "17 Nov". Unity package via GitHub releases (2021.3+). Fit: sibling N1/N2/N5. Verified.

### Localization

**GNU gettext**: https://www.gnu.org/software/gettext/ ("The latest release is 1.0"; page updated 2026/11/14) ; Godot PO workflow https://docs.godotengine.org/en/stable/tutorials/i18n/localization_using_gettext.html (`msginit`, `msgmerge --update --backup=none`, `msgfmt --check`; Windows installer link given). GPL tools, plain-text outputs. ADOPT in N5. Verified.

**Translate Toolkit**: https://github.com/translate/translate. GPL-3.0, 988 stars, Python ≥3.11, `uv pip install translate-toolkit`; converters to and from PO (e.g. `html2po`). Fits the uv-tool installer. Verified.

**Crowdin CLI**: https://github.com/crowdin/crowdin-cli. **MIT**, 325 stars, 5.6.0 "05 Nov"; 5.0 "complete rewrite in TypeScript, powered by Bun … no Java required"; "`--output json|toon` … built for AI agents"; ships agent skills. Needs a Crowdin SaaS project (pricing `unverified`). TRIAL, optional. Verified.

**Weblate `wlc`**: https://github.com/WeblateOrg/wlc. GPL-3.0, 48 stars, `pip install wlc`. WATCH (only if the person self-hosts Weblate). Verified.

---

## 4. Leads not verified (do not cite without opening)

- Unity VFX Graph / Niagara authoring by script (Niagara Python editor API, VFX Graph C# API). Engine Bridges should check.
- Unity Localization package and Unreal Localization Dashboard PO export/import commandlets (gather text).
- `fmodstudiocl` headless bank build and FMOD Studio scripting-terminal TCP port.
- Exact WwiseConsole flags for `generate-soundbank` (page body cut off).
- Kokoro community HTTP servers / ONNX / kokoro.js npm route (would fit npm-first better than Python).
- Material Maker MCP/agent companions seen in search only: `graysonchalmers/Tool-MaterialMaker-MCP`, `xrowex/codex-material-maker`. Not opened; unknown maturity.
- MMAudio (video-to-audio), YuE (lyrics-to-song), Stable Audio 2.5 API: licences not checked.
- Retro Diffusion output terms (page JS-rendered); PixelLab and Aseprite prices.
- Dialogic (Godot narrative), Articy:draft export CLI, ChipTone, Bfxr: not opened.
- `dcc-mcp-tiled`, `john-tennant-sjs/mcp_wwise`, `wfc-ts` from the prior run: not opened; treat as possibly fabricated.
- Whether the vendored `awesome-gamedev-agent-skills` v2.0.0 pack already contains audio/2D/narrative skills that N2 would duplicate. Engine Bridges or the integrator should check before N2 is sized.

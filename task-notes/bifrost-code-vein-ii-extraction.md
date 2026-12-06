# Bifrost Walker — Code Vein II character-editor extraction

## Active continuation — 2026-12-06

The user requested deeper recovery so the editor can be reproduced as-is locally for learning/testing, then changed into an original implementation. The full runnable outcome remains required; extraction alone is not completion.

Acceptance: A1 recover meaningful editor rules/data with byte-bound evidence; A2 identify native dependencies and resolve the prior native-analysis bottleneck; A3 build and execute a faithful local learning implementation with the necessary assets; A4 verify edit/cancel/commit/save/reload and record fidelity gaps; A5 retain reproducible tools/evidence and update this bundle. A3/A4 remain unmet.

Work ownership: root owns native analysis (`Continuation/Native`), asset-conversion investigation, integration, task record, and any future Unreal session (none acquired yet). `/root/cooked_decoder` owns `Continuation/CookedDecoder`; `/root/codec_harness` owns its completed `Continuation/CodecHarness` and current `Continuation/BodyLab`; `/root/body_solver` owns `Continuation/BodySolver`. Workers may not mutate the existing bundle or launch an editor. Prior failures are preserved. Do not raise timeouts, retry for green, or guess missing behavior.

Current evidence: A2 native decompilation bottleneck resolved using small non-runnable PE analysis carriers with unchanged source bytes/RVAs and explicit source/derived hashes. REA recovered the 680-byte appearance packing routine, body/colour/accessory/facepaint helpers, native class/struct descriptors, settings and meter constructors, and body-vector calculation. Full original source was not recovered.

A1 running: cooked decoder has parsed 2,126 Blueprint functions / 68 editor packages / 109,030 expressions / 980,507 bytecode bytes, with zero framing/bytecode errors; 29 body tables / 461 rows consumed exactly. Actual settings override accessory movement to 20 horizontal / 30 vertical; native-only defaults would have incorrectly implied 50. Body meters resolve to -1..1 with category-specific strides. Native defaults and cooked overrides remain separate evidence.

A3 needs-verification for bounded components only: `CodecHarness` reports 29,401 original-x64 differential cases, 382,213 float fields, zero mismatches; `BodySolver` reports 6,956 exact 24-byte vector comparisons, including every recovered row. Root must inspect reports and integrate current hashes before acceptance. `BodyLab` is running, providing local numeric experimentation; it is not the requested complete original editor. The excluded special-bone branch is being traced; do not call it root-bone behavior without evidence. Rendering, original assets in an independent runtime, full appearance edits and original save/commit/cancel acceptance remain unmet. A4/A5 remain open.

Current integration update: root inspected native codec/body reports and exercised BodyLab through its actual Windows UI (change/preview/cancel/pack; closed cleanly). The numeric lab is a verified bounded component, not A3 completion. Head is now the proven special bone; head kernel has 1,280 differential cases. MeterKernel reports 101,504 primitive comparisons, 4,800 step compositions and 9,600 getter checks. Root is integrating their APIs into a rendered editor study.

AssetExporter produced four original GLBs (male/female bodies, one head, one hair) with textures and exact hierarchy. Source-to-export checks preserve all eight skin influences; upstream four-weight truncation was fixed and failed exports retained. Root rendered and viewed both base bodies using isolated Blender 5.2.1 CLI processes. PBR conversion lacks original shader fidelity. Original cooked ZIP remains unchanged.

Ownership now: root owns Native, released BodyLab/AssetExporter, RenderStudy and new EditorViewport; cooked_decoder owns AppearanceCatalog (103 tables / 4,591 rows currently being independently verified); codec_harness owns EditorCore (C++ controller with Python FFI) and MeterKernel; body_solver owns BodySolver, including alias/propagation/head kernels. No game or Unreal session has been launched; no interactive Blender session yet. Root alone owns REA.

New source-bound findings: 12 alias prefixes per bone key; component-space scale operations; direct-child identity guards for non-propagating rows; female null advanced tables fall back to shared tables. Height modifies body-row vectors and overall character scale, and the full bridge is under verification. The complete original editor, all appearance categories, shader behavior, original persistence and A5 updated runnable bundle remain open. Continue integration and native recovery; do not call a partial body study the complete extracted editor. Reader-only Forge authority remains unchanged.

## Prior extraction checkpoint (historical)

**Incomplete: a runnable standalone editor was not produced.** Cooked assets, static metadata, and a replacement implementation brief are available locally. The original requested runtime acceptance remains open.

Target confirmed by the user: Code Vein II, Steam app 2362060, build 25298786. The Forge World project is `Bifrost-Walker`, repository `https://github.com/davgor/Bifrost-Walker.git`. Resolve its local source checkout using `Bifrost-Walker/.darkmechanicus/local/source-checkout.json`.

Within that code checkout:

- `ExternalAssets/CodeVein2/CharacterEditor/Notes.md` — complete findings, replacement brief, limitations, reproduction instructions.
- `ExternalAssets/CodeVein2/CharacterEditor/Cooked/` — local extracted content.
- `ExternalAssets/CodeVein2/CharacterEditor/Evidence/` — REA export, chunk selection, package imports, source identity, logs, and verification.
- `Artifacts/CodeVein2/CodeVein2-CharacterEditor-Extraction.zip` — bundled assets and notes; adjacent `.sha256` records archive identity.
- `Saved/Verification/CodeVein2/` — original working evidence and failed probes.

Verified extraction: **4,702 chunks, 4,346 cooked packages, 9,048 files, 458,376,419 content bytes**. All selected chunks match the IoStore inventory's lengths and 20-byte BLAKE3 hashes. Every serialized imported-package name in the extracted headers resolves within the extracted set; this does not cover soft references, native game services, shaders, virtual-texture streaming, or runtime-selected assets.

REA established the x86-64 shipping executable identity and inventoried its PE resources. SHA-256: `524ad82b035e8b5810344b17ff55fa4b8bd2c12b9a9f577ee03f0b37380e7685`. REA native string analysis timed out at the client boundary; no native pseudocode was recovered. Asset extraction used the installed UnrealPak IoStore reader. The separate Pak index was encrypted and not extracted. UnrealPak's package-description attempt also failed; both failures are preserved rather than reported as passing.

Static evidence covers the system/data-manager/component split, UMG menus, body/face/hair controls, accessory transforms, clothing/dye categories, avatar save/load, and preview environment controls. Exact control ranges, data-table values, save encoding, runtime transitions and rendering fidelity remain unverified. The detailed brief separates observations from proposed Bifrost implementation choices.

To fulfill the remaining runnable-editor request: recover or replace required native classes/services, establish the standalone entry point and compatible cooked runtime, resolve dynamic assets/shaders/audio, then demonstrate independent launch, editing, cancel/commit, save and reload. Do not substitute a launcher for the full game and call that standalone extraction.

This is a local reference extraction, not imported Bifrost gameplay or editable source assets. Bulk content remains in the repository's ignored asset/artifact paths. No external storage or redistribution license is established. No Bifrost runtime code was changed; build/editor/package gates were not run. Dark Mechanicus supplied only a reader capability, so no ticket, approval, or checkpoint status was changed.

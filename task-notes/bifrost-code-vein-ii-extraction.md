# Bifrost Walker — Code Vein II character-editor extraction

## Active continuation — 2026-12-06

The user requested deeper recovery so the editor can be reproduced as-is locally for learning/testing, then changed into an original implementation. The full runnable outcome remains required; extraction alone is not completion.

Acceptance: A1 recover meaningful editor rules/data with byte-bound evidence; A2 identify native dependencies and resolve the prior native-analysis bottleneck; A3 build and execute a faithful local learning implementation with the necessary assets; A4 verify edit/cancel/commit/save/reload and record fidelity gaps; A5 retain reproducible tools/evidence and update this bundle. A3/A4 remain unmet.

Work ownership: root owns native analysis, integration, task record, and any future Unreal session (none acquired yet). A separate cooked-data worker will own only `Saved/Verification/CodeVein2/Continuation/CookedDecoder/`. No worker may mutate the existing bundle or launch an editor. Native analysis is running; cooked decoder is ready for assignment. Both feed A1/A2; implementation and runtime verification depend on their evidence. Prior failures below are preserved. Do not raise timeouts, retry for green, or guess missing behavior.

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

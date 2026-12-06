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

Body slice accepted, full A3 still open: `EditorViewport/Launch.ps1` now runs an independently implemented body editor with original male/female GLBs, all 12 recovered controls, eight body types, verified height/table/head/alias/child-guard behavior and mesh-relative scale. `integration-v2/report.json` passed 24 gender/control geometry changes, 16 gender/type evaluations and four rendered cancel/reload checks. Root observed UI launch, height step, cancel, gender switch, commit, save and reload; `ui-verification.json` records actual actions/current source hashes. First interactive launch failed because a startup-file reload invalidated the Blender window; corrected by retaining the already-created factory-startup window. Failure logs retained. Native kernels have independent original-code comparisons; Blender presentation is not bit-exact Unreal rendering. Local study persistence is not the game's save format.

Interactive ownership: root owns Blender PID 5452, window returned by Computer Use as 9636022; current local study is committed female/Type1/neutral, saved to `EditorViewport/states/character-study.json`. No Unreal/game runtime opened. Do not reuse a stale window handle without observing current state. Root may continue while this study window remains open; no worker may modify its loaded DLLs.

Current workers: cooked_decoder owns `AppearanceAssets`, extracting 1,669 catalog mesh references with shared texture/raw-chunk storage; codec_harness owns `AppearanceCodec`, recovering full 680-byte appearance encoding/decoding; body_solver owns `FaceSolver`, recovering face controls and head graph application. Their earlier BodySolver, EditorCore, AppearanceCatalog outputs are released and frozen. Full catalog is accepted as serialized data: 109 tables / 6,316 rows / 5,758 direct packages, independent parsing and nine checks passed, 48 dangling handles explicitly retained. Full native codec and inverse pseudocode are now retained under Native. Face, clothing/hair/accessory composition, original shader fidelity, original persistence and updated bundle remain open. Next work is those integrations, not another body-only completion claim.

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

## Continued face and component recovery

Full A3/A4/A5 remain open. Original head, teeth, HunterStandard inner and gloves assemble coherently in `EditorViewport/assembly-v3/component-assembly.blend`; all 22 source images were independently reopened and found packed. These four selected components do not establish original complete default initialization. Boots and Male10 hair assets are now extracted and verified for further assembly.

`FaceSolver` recovered the exact cooked ControlRig graph (294 instructions, 20 local targets), native property-copy bridge, and native scalar controls. Original native comparisons verify 3,000 face-rig math cases, 2,240 scalar setter cases, and 4,636 eye/ear-angle cases. Root integrated the body-then-face local transform pipeline into `EditorViewport/scene_adapter.py`. `face-integration-v2/report.json` passes all 20 target geometry changes with exact restoration plus four scalar endpoint geometry checks, including the original MT_PointedEar morph. Original shader effects remain unreproduced. `integration-v3/report.json` passes the existing 24 body-control geometry cases, 16 body-type cases and four cancel/reload cases after the initial face-path addition; later morph-only additions do not affect its face=None path.

REA directly recovered default-preset initialization in `Native/default-preset-init-evidence.json`: gender selects Male/Female from DefaultPresetList; legacy names precede populated row handles. Default Male hair therefore uses Male10 despite its Male1 row handle. Body preset slots 0..8 copy to the nine runtime parts, slot9 is ignored. AppearanceCodec retains bounded full-packet helpers and verified lookup primitives, but original full appearance hydration, runtime unlock ordering and game-save compatibility remain incomplete. New AppearanceController C++ local-study transactions are assigned to codec_harness; EditorCore loaded DLLs remain frozen.

AppearanceAssets extraction continues (396 verified and three source-only at this checkpoint, 1,270 pending). Corrected original virtual-texture gaps and tile padding with source evidence; failures and invalidations remain recorded. No placeholder textures substituted. Root remains sole UI/REA owner; interactive Blender PID5452 is the older body-only build and is not the updated component/face editor. No game/Unreal runtime or deployment occurred. Updated runnable bundle remains outstanding; preserve the original extraction ZIP unchanged.


## Combined character study and next work

`EditorViewport/LaunchCharacter.ps1` now runs the combined component/body/face study. Male7/female9 original mesh assemblies use native default name precedence and body presets. Native mesh creation14610f720 attaches MouthMesh to FaceMesh via AttachParent+b0; teeth run CopyPoseFromMesh from attached parent, not a second face rig. Root corrected the early assumption; historical component-v1 failure/provisional output is preserved. Male99/female251 mouth bones and parents exactly match their head source hierarchy.

`character-integration-v2/report.json` passes40 checks:24 body geometry,12facegeometry,two defaultfemalehairlength andtwo combined transaction suites (dirty save/reload, cancel, clothingcancel, invalidloadpreservation). New AppearanceControllerC++ passed97native+21APIchecks. Face C++ provides exact sixsetter/getter controls,20rig targets andfacebalance. HairSolver11,500numeric+36bridgecases passed; only final length stage for defaultfemaleFront/FrontSide is integrated. Hairphysics/precedingrotationdrivers remain open. No re-running failed tests to seek green: component-v1 lackedfemalegloves, corrected byactualextraction; metadata-driven mouthpose correction is explicit.

Actual UI verification: character-ui-verification.json records earliercombinedbody/facewindow actions. character-ui-verification-v2.json records currentHairwindow load/zoom/step.500→.525/cancel. Current root-owned BlenderPID17784/window66325016 is committedfemale loadedfromcharacter-states/character.json, Hairtab open. OldownedPIDs5452and1700 were closed aftersavedstateverification. All Face/Hair/Body/Meter/EditorCore/AppearanceController/AppearanceCodec lookup DLLs are loaded and frozen. RootsoleUI/REAowner.

MaterialStudy accepted bounded extraction:9 originalmaterialpackages,13resourcehashes,454originalDXILrecords,728routes and3,372structuralchecks. MaterialSolverworker is now reconstructing original preshaderVM andselectedcolor/mask calculations; shaderfidelity stillunmet. body_solverworker nowowns PakIndexRecovery toinspectoriginalasset-index keyregistration forlocalization/audio, no game/license/runtime changes. cooked_decodercontinues1669mesh+4041surfaceextraction;48nonrenderdirectreferencesare45DataTables+3StringTables. No updateddeliverybundle exists yet. Rootbuild_learning_bundle.py is preparedbutnotexecuted; itrequirescompleteindices andwillneedportable-launch/hashverification. LEARNING_NOTES.md recordscompletedandmissingbehavior explicitly.


## Portable runtime and archive access checkpoint

Still incomplete: full original editor, material rendering, remaining categories and final bundle have not passed acceptance. Existing owned Blender PID17784 remains the unchanged combined body/face/hair study.

Root prepared a 16-mesh relocation subset at AppData/Local/BifrostWalker/PortabilityCheck/v1 using the actual bundle rebase helper. All non-URI GLB JSON, BIN chunks and texture bytes match source. The relocated build passed the40 integration checks; both rendered reference assemblies were visually inspected. A separate I/O boundary check forbids original Continuation/game reads and passes with14 local DLL loads and21 local Python modules. Evidence is preserved under Continuation/PortabilityEvidence. This is a subset portability test, not the final complete delivery.

PakIndexRecovery is accepted for read-only archive-directory recovery: four original primary index SHA1s match, original callback output matches privately reconstructed bytes, and all12 primary/secondary hashes plus111412 paths have independent comparison. Private key stays outside repository/bundle. Redacted provenance and explicit deliverable manifest are under PakIndexRecovery. cooked_decoder now extracts original localization/config/audio payloads and checks translation source hashes; actual audio event binding remains open.

MaterialSolver worker reports numeric VM9073, uniform packing8192 and three bounded original-DXIL/WARP dye slices8192each; root acceptance/input-chain integration still pending. Original texture sampling, gradient inputs and full lighting are excluded. Root added native material slot loop evidence14615e600 and existing/dynamic material helper14615e430.

body_solver now owns FaceSelection (new files only), recovering native head/mouth selection and side effects. Root supplied14611ae10,14611cab0,14611b010,146144570,14615eb30 REA evidence. Head selection resets four eye controls to native .5, keeps ears, preserves compatible mouth or suffix-selects, and remaps male beard style. Beard row+60 is an enum byte, not a bool. UI integration requires compatible head/teeth graph evidence first. Earlier missing-procedure analysis is preserved; corrected entry-seeded carrier resolved14615eb30.

build_learning_bundle.py now shares copy_runtime with relocation staging and includes MaterialStudy/PakIndexRecovery allowlisted evidence and PortabilityEvidence. Full archive not yet built; mesh/surface/raw guards remain mandatory. MaterialSolver/FaceSelection/localization outputs still need integration into the builder after worker acceptance.


## Head selection integration accepted (bounded)

Full original-editor acceptance remains open. FaceSelection final DLL SHA2565a32ba667dbc83404fe7ecb7f45aed3309f67061641ce2cfb77ea01c1f9a41ba is frozen and manifest25files verified. It passes4686 native/composed cases. Native bFallbackEnabled defaults true at14610ead8; original No_Teeth nested refresh quirk is investigated but deliberately not exposed through ordinary adapter/UI.

Root head-component-coverage.json verifies18heads/126compatiblemouth associations, all mouths PPABP_Head_Default and matching names/parents. All18heads inherit same recovered graph; their per-row limits vary. EditorViewport now exposes head+compatibleteeth selectors and original recovered English face labels. head-selection-integration-v1 PASS18heads126mouths, native-reset state, ear preservation, geometry changes, cancel/load. character-integration-v3 PASS40 regression checks. Rendered Male9 and Female3 were viewed; original material fidelity still absent.

Root observed actual head Male1->Male3 (four eye controls reset .5, compatible Default teeth), Jagged teeth selection, cancel to originalMale1, then load existing committedFemale1. character-ui-verification-v3.json pins source/DLL hashes/actions. Owned oldPID17784 closed after committedstate observed; current ownedBlenderPID2704/window27133780 is committedFemale1 inFace tab. FaceSelection and all prior loadedDLLs are frozen.

MaterialSolver accepted numeric checkpoint93files/6788302bytes; root verified every allowlist hash, VM9073/packing8192/color3x8192/API16 reports. Initial hair D3D12 failure was unsigned DXIL; validator signing fixed cause, both reports/containers retained. worker continues InputChain to recover source texture/UV/sampler behavior, no renderer acceptance yet.

body_solver now owns AccessorySolver, recovering full placement (body/height/socket dependencies), root supplies REA. cooked_decoder near mesh-phase finish then4041 surfaces/raw closure. Root builder now includes FaceSelection/MaterialSolver checkpoint manifests, original localization resources+430labelresolution, Native helpers and pinned Capstone/Unicorn runtime packages. New full bundle still unbuilt and must pass completeindices/relocation/archive validation.

## Complete source extraction; bundle and remaining runtime work

Current source indices are complete: 1,666 verified meshes and three original zero-LOD helpers; 4,041 verified direct surfaces; all 5,758 direct raw roots and their import closure, 12,994 original packages. Full final source CAS audit is still running. No complete v2 delivery archive has been built yet.

Accepted frozen material checkpoints: MaterialSolver 93 files, InputChain 69, Orientation 35, Palette 28, RenderInputs 8, HairDispatch 27. Root copied/hash-checked the initial recovery evidence snapshot (2,488 files/578,900,023 bytes), then separately checked Palette. Numeric VM, packing/color slices, UV input mapping and canonical palette/skin/hair dispatch are bounded evidence, not original rendering acceptance. Active hair pattern is BC7 1024x512 and overrides the leaf BC1 256x128 fallback. VT SRV/sampler setup remains under investigation.

EditorViewport/material-orientation-v2 PASS validates all four imported UV channels, 32,768 pixels and two actual image-node rendered samples. First attempt failed a byteStride assumption; corrected strided access and retained original failure. world-basis-v1 PASS checks 8,885 vertices/251 bones: native world points map to Blender (X,-Y,Z) metres, while joint-local transforms use SwapYZ. World and local bases must not be conflated. Current UI has not changed; root-owned PID2704 remains committed Female1 on Face tab, loaded DLLs frozen.

AccessorySolver/accepted-checkpoint-v1.json is immutable (64 files plus20 external evidence dependencies, 28,490 bounded cases): native editing, Euler conversion, relative placement, world absolute-channel composition, exact111 socket TRS and native CDO defaults. Incorrect earlier visibility inference was withdrawn: helper143db9cd0 is SetAbsolute, not visibility. Ordinary accessory placement uses absolute scale. Raw sockets corrected88 values rounded by text export. Original selection initialization and socket lookup/local-to-world are separate ongoing Selection/SocketBinding checkpoints; no accessory UI claimed.

Builder now retains source geometry, source package/import closure, original localization/voice candidates/config, all accepted material manifests, original immutable ZIP and independent relocation evidence. Tooling freeze is289 files; full bundle still requires assembly, manifest/ZIP audit and relocation/runtime checks. No game/Unreal launch, source commit, upload or Dark Mechanicus grant/ticket mutation occurred.

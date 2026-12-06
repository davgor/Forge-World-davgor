# Animation profile study — 2026-12-06

## Current status (supersedes historical checkpoints below)

COMPLETE: extraction, profiling, storage and independent verification for both games, with explicit fidelity limits. All owners completed A1-A4.

Code Vein II: 27,636 profiles; 21,271 decoded bone streams, 22 explicitly partial streams, one curve-only sequence, 6,342 compositions and 357 standalone skeletons. Wuthering Waves: 150,220 profiles; 127,508 decoded bone streams, seven curve-only sequences, 26 source sequences with no sampled channels, 22,679 compositions and 2,560 standalone skeletons. Public maintainer keys resolved the historical Wuthering archive blocker.

Combined offline library: C:/Users/davgo/Documents/GitHub/Bifrost-Walker/ExternalAssets/AnimationStudy/index.html. Final catalog audit passed all 177,856 profiles and 330,529 unique short file links with zero errors. Raw packages, skeletons, decoded data, profiles, tools, provenance and manifests are stored locally. Exact game-runtime playback equivalence is not established; numeric motion audits are sampled, source/storage audits cover all canonical files.

Final shared manifest verified: 31 files / 798,416,048 bytes; SHA256 838b8d8a4f41457f17fed293993f4c12d280e03093f5dcdf76c8d18e3250e0f5. Hardlink payloads independently covered by catalog and game manifests. Report: Saved/Verification/AnimationStudy/Integration/final-shared-manifest-verification.json. Temporary server stopped, browser test tabs closed, no remaining owned jobs. Bulk files ignored by Git; source games and project runtime unchanged.

## Request and historical work log

Requested: deepen the current Code Vein II investigation into animations, add Wuthering Waves, extract and store animations and reusable profiles for learning.

Scope: local reference library. Source games and active character-editor study stay unchanged. Bulk assets remain in ignored ExternalAssets; no game runtime integration or distribution requested. Preserve failed probes; no retries, timeout increases or skipped tests to obtain a pass.

Acceptance:
- A1: establish installed build identity and animation inventory for both games, with inventory coverage stated.
- A2: store extracted animation clips and necessary skeleton data with source paths and content hashes; verify extraction and distinguish cooked assets from decoded motion.
- A3: derive usable profiles from decoded evidence (duration, sample/frame rates, tracks, root movement, events where available); never substitute name guesses for observed timing.
- A4: provide reproducible tools and readable learning index; independently verify outputs and retain unresolved gaps.

Owners:
- /root/code_vein_animations — complete, A1–A3 Code Vein II. Owns Bifrost-Walker/ExternalAssets/CodeVein2/Animations and Saved/Verification/AnimationStudy/CodeVein2.
- /root/wuthering_animations — complete, A1–A3 Wuthering Waves. Owns Bifrost-Walker/ExternalAssets/WutheringWaves/Animations and Saved/Verification/AnimationStudy/WutheringWaves.
- /root — complete, integration, A4, independent verification, this record. Code checkout C:/Users/davgo/Documents/GitHub/Bifrost-Walker.

Active neighboring chat: Extract Code Vein character editor (01a249f9-20d4-7c00-8a1a-86ff0c4715a0) owns its Continuation directories, REA active native target and Blender/editor resources. This study does not mutate those resources. Existing extraction/tools may be read and copied into owned paths.

Starting evidence: Code Vein II Steam app 2362060, prior build 25298786 at D:/SteamLibrary/steamapps/common/CodeVein2. Prior IoStore inventory and CUE4Parse parser/conversion source available. Current identities must be checked. Wuthering Waves installation not yet established. Roughly 610 GB free on C and 229 GB on D at discovery.

Additional owner: /root/animation_verification owns Saved/Verification/AnimationStudy/Verification; reviews decoder semantics against installed Unreal source and verifies actual worker outputs independently.

Observed progress: Wuthering Waves located at D:/SteamLibrary/steamapps/common/Wuthering Waves, resource patches report 3.7.0. Initial probe mounted three unencrypted config paks; animation extraction remains blocked by encrypted archives while supported local key/config paths are investigated. No Wuthering animation extraction claimed.

Timing review: installed Unreal source uses (NumKeys - 1) intervals over SequenceLength; RateScale multiplies runtime playback rate and does not change source duration. Existing CUE4Parse DTO and legacy converter timing fields do not consistently preserve this. Profiles must retain source length and rate separately and label source sampling versus exported timing. Additive conversion, sparse tracks, root lock and missing montage references need explicit validation, not just parser success.

Status: extraction and profiling incomplete; worker results pending. No animation extraction acceptance claimed.

## Extraction checkpoint

Code Vein II A1: full IoStore class scan read 149,872 packages with zero scan errors. Selected 27,992 skeletal animation/composition/skeleton packages: 21,294 sequences, 5,598 montages, 357 skeletons, 297 BlendSpace1D, 156 BlendSpace, 104 composites, 100 aim offsets, 87 pose assets. This scope excludes encrypted standalone Pak contents and is not all engine/UI/camera animation behavior. Bulk export is running; custom native notify schema gaps are being repaired in versioned mappings without changing the running batch. Initial failed attempts retained. Final canonical profiles and verification remain pending.

Two non-additive decoded probes independently match original IoStore BLAKE3 and sizes. Timing: 5 s / 301 samples and 2 s / 121 samples, both 60 Hz, 658 skeleton tracks. Key numerics, quaternion norms, skeleton shape and root-key metrics checked. Constant-channel compaction verified exactly lossless: 735,060 duplicate keys removed from 3,493 channels across both probes. Additive reconstruction is separately labeled, not established as runtime-equivalent. Notify timing may be out of clip bounds; no gameplay hit/cancel/contact windows inferred.

Wuthering Waves A1/A2/A3: blocked. 560 real Unreal archive paths, 557 encrypted/unloaded, 251 key GUIDs. Three readable config archives contain no uasset animations. 3,035 opaque config records (406,208 bytes) retained with source provenance; these are not clips/profiles. Static and historical-dump key candidates yielded no valid keys (1,114 + 3,899 archive header checks). Native key registration anchors found, but on-disk wrappers contain invalid instruction data; protected/encoded cause is an inference, not a named protection identification. Isolated REA CLI evidence ev_6d95bab8b6d58bb9af91c2063ba2fd6fe3bee4bedf3e3484e698adecc33c4a8f retained. Historical dump builds differ and target code pages were absent. User confirmed they have neither a matching archive key mapping nor decrypted export. No game runtime or anti-cheat changes performed.

Root independently verified the current Wuthering storage manifest: 3,053 files / 51,739,991 bytes, zero missing/hash/size errors. Manifest digest 555449a137fdda56ca6692049742b6428920f058cd8d7174d00d1a7d89f76a43; final additions may require updated verification. Full task remains incomplete because Wuthering clips and profiles are unavailable.

Integration: root owns Saved/Verification/AnimationStudy/Integration and ExternalAssets/AnimationStudy. build_catalog.py will consume canonical per-package profiles and create an offline searchable index, JSON and CSV. render_profile_preview.py renders exact stored sample poses (no interpolation, meshes or runtime); probe preview observed. Final index and notes await stable canonical output.

## Decoder correction — active

Original bulk export failed at package 9,742 with native access violation in CUE4Parse nReadACLData through additive reference conversion. 9,741 completed records and all stored cooked bytes retained. Some earlier metadata failures came from native notify schema gaps; exact recovered mappings-v2 are prepared.

Deeper validation found serialized virtual-bone definitions were not appended by CUE4Parse to its reference skeleton: e.g. raw skeleton 658 bones, source animation references index 666. Thus earlier decoded output omitted virtual tracks and native bind-pose lookup could exceed array bounds. Earlier numeric/hash audits remain valid only within the raw-skeleton subset; full decode acceptance is withdrawn. The verifier annotated its reports accordingly. This is not a flaky run: code and coverage defects must be fixed before a changed run.

Worker is constructing virtual bones/rest transforms according to installed Unreal source, guarding native payload/array bounds, and preserving raw additive deltas rather than unsafe reference-pose reconstruction. Corrected outputs will use Decoded-v2/Skeletons-v2; earlier outputs retained. All earlier decoded sequences require corrected export, composition metadata can be reused. Exact crash-triggering clip and short additive failures must pass corrected probes before resuming bulk work.

Preliminary library UI was opened via local HTTP and search/decoded filtering/rendering verified. It is prominently marked provisional and Wuthering blocked. Catalogue source selection will prefer canonical-profiles.jsonl once final output is verified. Root HTTP test server session 4481, bound127.0.0.1:8766, must be stopped at final cleanup. Browser test tab unmarked/temporary.

Wuthering frozen manifest now3,056 files/51,751,316 bytes, SHA256040bacac8130475f78f1f8a3b8d6ac7db9b1f5fc6093ec65cf14ccf667829144. Root final storage audit and independent reviewer source/footer audit passed. Bounded investigation accepted as blocked; animation extraction remains unmet. Wuthering worker completed with no pending processes.

## Corrected extraction checkpoint

Independent v8 probe accepted: six packages, five decoded sequences including exact earlier native crash/additive failures; original IoStore BLAKE3 matched, source track maps fully represented, ACL sample/header/hash checks passed, 46 virtual rest transforms independently recomputed. Earlier non-additive raw-bone channels unchanged. Native buffer length/header size, map bounds, allocation checks are now enforced before decode; additive delta scale default remains zero. Earlier v1 decoded coverage remains superseded.

v2 then exposed guarded retarget-reference size variants (no native crash): Human raw3420+26 virtual bones, some supplied retarget poses contain3441 transforms (21 virtuals). Independent v9 audit proved all21 source virtual transforms match the declared source/target order; missing five defaults can be derived. Profiles preserve exact original transform-array SHA256/length and label derived suffix. No arbitrary padding/truncation accepted.

v2 was deliberately checkpointed after10,671 complete JSONL records, no partial tail. v3 has17,033 targets:14,269 unfinished,2,402 decode repairs and362 notify mapping repairs. Three owned, isolated process roots are running under ExternalAssets/CodeVein2/Animations/Partitions/v3-00, v3-01, v3-02, with frozen binaries/mappings and disjoint writes. Canonical profiles will reuse valid earlier metadata/expanded-motion records and prefix partition artifact paths, retaining artifact_root for internal relative references. Full canonical acceptance still pending.

Independent81-clip checkpoint audit covered observed skeleton/pose/codec/interpolation combinations: all source hashes/maps/sample counts passed;5,612,740 numeric components checked. It does not accept remaining failed or unfinished packages.

Root shared catalogue/preview tools also copied under ExternalAssets/AnimationStudy/Tools. Current HTML/JSON/CSV are preliminary only; regenerate from canonical profiles, finalize notes and source-bound preview, verify links/UI, copy final audit evidence, stop test server4481, and update this record before final response. Overall outcome must remain explicitly incomplete due Wuthering unless keys/export arrive (user said none available).

## Wuthering key blocker resolved — resume extraction

A final primary-source public-tool check found the mapping maintainer's commit21757cc025d5c7660fa4ad485411f4c5e35aa025 (yarik0chka/wuwa-keys, published3.8.0 update). Offline CUE4Parse header validation passed for all557 encrypted archive paths, with no missing/rejected keys. Evidence is in Saved/Verification/AnimationStudy/WutheringWaves/PublicSupport/public-support-report.json and header-checks.json. This resolves the missing-key blocker; the earlier blocked bundle remains historical and unchanged. Header acceptance is not payload extraction or animation completion.

/root/wuthering_animations was resumed to resolve active launcher/content patch ordering, mount actual archives, inventory classes and extract/decode/profile/store animations. Use validated public data; do not upload game files or launch the game. Current Wuthering acceptance A1–A4 remains running. The user's lack of a personal key/export is no longer a blocker.

Code Vein II three v3 partitions completed17,033 records. Final31 exceptional records are being repaired/verified:6 mannequin property schemas,2 short reference-pose cases,1 curve-only facial animation (4 float curves, bone sampling not applicable),22 clips with missing source defaults for5 virtual bones/7 channel groups. For those22, all encoded channels are retained but unknown default-dependent channels are omitted and explicitly masked; status decoded_partial_defaults, not complete full poses. No fabricated defaults accepted. Canonical library and final full audit pending.

## Code Vein II accepted source corpus; Wuthering extraction active

CV canonical SHA256 b581690ec1fad56e5aaafcc4b54002dca72ab3631fe257a71427832a7da059ef is frozen. Independent verification accepted all 27,992 original chunks (2,194,104,408 bytes), all 21,293 skeletal gzip files (13,167,883,935 bytes), and 235 numerical clips (30,779,713 components), including all 22 partial-default masks and one curve-only clip. Original 69 audit failures were verifier defects (float32 arithmetic and absent ACL scale tables), preserved and causally resolved without asset changes. Root additionally verified all 6,342 composition metadata identities and all 357 standalone skeleton hashes/hierarchies/reference transforms. Full report: Saved/Verification/AnimationStudy/Verification/cv2-verification-summary.json.

Root catalog initially failed 5,614 file links because normal Windows paths exceeded MAX_PATH. Extended-path IO confirmed source files existed. Changed implementation creates short same-file hardlinks under AnimationStudy/Files, retaining original paths and filesystem-identity manifest. Canonical game files untouched. Changed catalog verification running, no unchanged rerun. Final CV preview regenerated from canonical 667-bone source.

Wuthering active 3.8 mount inventory covers 626,099 uasset paths; near-final count exceeds 127k sequences. Sample clips and composition assets decode. Full extraction is active and no longer key-blocked. Worker checks disk headroom (root observed 508.32 GiB free) before large decode. Do not end task until actual extraction and integration accepted or a concrete irreducible blocker is documented.

## Wuthering bulk checkpoint

Corrected diverse pilot accepted: 52 decodes (32 raw additive), all 112 source files independently reproduced without CUE (AES prefix/Oodle). All 131 selected source indexes independently verified (129 encrypted, two plain). Whole selected archives SHA256 pinned: 61,897,052,157 bytes. Neither 40-hex manifest field matched indexSHA1 among 87 rows; semantics unknown, do not claim these are index hashes. Relative numeric mount ordering is an explicit inference; patches include7/18/20. Source selection excludes legacy outer3.7 tree.

Three disjoint export shards now active under ExternalAssets/WutheringWaves/Animations/Current/shard-00, shard-01, shard-02. Planned152,773 packages including152,768 animation/skeleton +fivecodec dependencies. At worker checkpoint~11k exported, two no-bone-track cases retained for classification. RAM2.2GiB free and disk>490GiB; worker monitors 100GiB disk reserve. Root schema inspected montage+sequence rows and is compatible. Canonical must prefix artifact paths; standalone skeleton index requested.

Root final catalog generator now compacts UI columns, adds Game filter, and resolves checkoutabsolute. Changes tested in CV UI; full JSON/CSV identical until next absolute-path build. Tools copies need refresh after final combined build. All content ignored by git check-ignore.

Wuthering manifest semantics now identified independently: thirdcolumn whole .pak SHA1, fourthcolumn whole .sig SHA1. All87 signatures-file hashes match; worker verifying all87 archiveSHA1, all131 alreadySHA256 pinned. This is file identity, not cryptographic signature validation. Numeric priority runtime behavior remains inferred.

Wuthering ~32k exported; independent216 novel representatives fromfirst10077rows passed432sourceentries/13,020,503numericcomponents. Incremental full-source audit covers28166immutable completedrows now, with cursor advancing only afterpass and per-row SHA/filehash/size/mtime/inode forfinalcanonicalreconciliation.

Bulk flagged one new source SHAspan edge: encrypted uncompressed61-byte payload hashes61ciphertextbytes excludingAESpadding. Repair code will use min(CompressedSize,encryptionLimit), preserve failure, verify changed case independently, and revisit affectedrows. Five no-bone-track clips awaiting source empty/curveonly/unsupported classification; never substitute fabricated motion.

Wuthering v7 exception pilot accepted independently: five sequences genuinely contain no sampled bone/float-curve channels. Final decode_status no_sampled_channels; frames/rate null, track_count/curve_count0, no decoded file; duration, raw_serialized_bone_sample_count and notifies preserved. Root generator/filter/verifier now supports this status (Tools copies need finalrefresh). Tiny61-byte source hash excludes3AESpaddingbytes, independently reconstructed exactpayload. All87manifest wholePAKSHA1 passed.

Root inventory sum found152780 selected objects vs152768packages (12extraobjects); worker alerted to reconcile object identities, including127541sequences and121aimoffsets (1172D+4 1D). Canonical final counts must use object counts, not package count.

Root produced Wuthering exact-sample skeletal preview from first verified-compatible current sequence Climb_Move_Start_Left (58bones, frames0/25/50). At ExternalAssets/AnimationStudy/Preview/WutheringWaves/wuthering-motion-preview.png +preview-provenance.json. Source decoded SHA256fff371ad064724a556d009637b08e19f3c2b7fff39226f333649e2ea97424f93, skeleton e37a83e8cc08d5cf7a3f4d7b635bb0c1dac3b0504116e40811eb12254758fe34. Caption clipping observed and fixed with wrapped title and three centered short lines; revised image visually checked. Needs finalcanonical binding check. Preview script gained --image-name and extendedpathIO; copy finalscript tosharedTools.

Worker ~60k/152773, no additionalfailurecategories. New legacy compression and mesh-space additive types sent independentverifier; source additive_type preserved, no runtime reconstruction. Disk462GiBfree.

## Both canonical collections frozen; integration active

Wuthering canonical ready SHA256b531544461e24516912a677c8074b3df3e57b069763aaa5cb83139610de2ae69. All152773packages (152768selected+5codec) and152780selectedobjects reconcile.150220animation/composition profiles:127508bone streams,7curve-only,26no_sampled_channels,22679composition;2560standalone skeletons. Repairset31packages (27initial +4tinycodecsettings), all62sourcefiles independently reconstructed, all26no-sampledsourceclassifications accepted. No unresolved extraction/codec errors in finalrows.

Root running combinedbuild session33664 and Wuthering composition/standalone-skeleton verification session83920. Sharedindex expected177856profiles; allpaths shortsamefilealiases. Independent batch3 auditing remaining66219base rows, then finalcanonical reconciliation; producer finalmanifest/notes packaging pending. Root stillmust verifybuiltcombinedcatalog andUI, bind/regenerate finalpreviews, finalizeNotes/copyTools+reports, write sharedmanifest, stopHTTP4481, updatecurrenttaskstatus beforefinalreply.

Root Wuthering metadata+skeleton audit PASSED all22679composition identities +2560standalone skeletonhashes/structure. Session83920done. Combinedbuild33664 stillrunning; process9864 verifiedactive, ~572MB workingmemory atcheckpoint. Do not restart it. FullsourceprofilesJSONL frozen.

Both finalpreviews regenerated from absolute canonicalroots with extendedpathIO and sourcecanonicalSHA bound. CVpreview remainsABDMonica; Wutheringfinalpreview nowAttack01 (242bones, frames0/67/135; decodedSHA751bd876c7eb11250e1ba93107d2ca5a0b419590846f030b3acf196289a2ae45; skeleton0d5bdc899bfd549b6e04185c3259f4588892f393245981caa8e3e1cbb4caeed2). Both images visuallyinspected; pixelstats confirm captionlines present (image display appearedtoomit repeatedcaption, actualpixelsmatch). Newpreviewprovenance includes decoderbasis/semantics and bothcanonicalSHA.

Combinedverify_catalog.py optimized BEFORE firstcombinedrun: eachunique alias/source is fullyresolved/existencechecked/samefile+sizecheckedonce, rowreferences reuseverifiedpaths; provenance uses exactabsolute-equalityfastpath thenresolvefallback. No checks removed. Need run oncombinedindex afterbuildercompletes, save reportnewname.

Both agents complete and accepted. Wuthering finalreconciliation passed152773canonicalpackages,436678requiredfiles,152804originalrowhashes incl31superseded;1279numericclips/46240378components. Allcurrentbonegzips29034618481bytes hashed. Producer final617879filemanifest107870917255bytes, exactCurrentpathset617873+sixrootartifacts passed. ManifestSHA1d86e0349be563bd00cfa63e05fd3a59a78767e7bc6926b982d1727ef1b0ab93.

Combinedbuild33664 finished177856profiles,148779decoded+22partial+8curveonly+26nosampled+29021composition. Combinedverify_catalog session98611 RUNNING; do not restart. It hashesoutputs at END, so willbind currentpackedHTML.

Browserfound realsizefailure for104763880-byte originalHTML (nativepipe frame limit); failedresponse preserved inpackingreport. Fixed via pack_catalog.py losslessgzip/base64UIarray+native DecompressionStream, noexternalfetch. Fileactualsize23240636, SHAefe8106fa7b3fecd369f6299f2d2f2f58bb5a7288dbde2e6a3eb3ac7e0933c66. UIarrayroundtripbytehash9b3096bb6aeb9aef3284b1e490385d5786958c3506f0fc56f61609e8d71d6bde unchanged177856rows. Initialpackingreporthashednewline-normalizedtext; correctedactualfiledigest andretainedoldhash underexplicitnormalizedlabel. Futurepacktoolusesread_bytes/write_bytes.

Actualnewbrowser tab2loadedall177856, verifiedfilters Wuno-sampled26/curves7/CVpartial22, WusearchAttack01onehit4.5s136samples30Hz, noconsoleerrors; finalscreenshot1280x720readable. Botholdtab1andnewtab2CLOSED; browser-completeemitted. HTTPserver4481STOPPEDviaCtrlC, sessionreportedexit1fromintentionaltermination. No browser/serverlefttopreserve. SharedToolsreportsupdated; Notesfinalbodywrittenbutfirstparagraphstill sayscombinedlinkauditrunning. After98611passes: replacependingline, copyfinalreport, create&checksharedmanifest excludingFiles aliases, updatecurrenttaskstatus, finalconcisewith22partialdisclosed andlinks.

CORRECTION: combinedvalidator98611 FAILED with TypeError, nofinalreport:133Wutheringclips haveoneposeandintentionalnullinferredrate. Failure preservedcatalog-combined-first-failure.json; all133sourceNumFrames=1,decodedframes=1andchannelkeycounts<=1 independentlyconfirmed. Fixedchecker distinguishesone-sample/no-intervalfrommultisampleinvalidrate. Also usesextendedpathresolution toavoidMAX_PATHfallbackwalk;133actualold/newresolvedpaths comparedidentically. Diagnosisreportpassed; data/UIunchanged. Changedfullvalidatorstartedagain (newsessionfromnexttoolresult); mustawaitbeforefinal. HTTPstoppedandbrowserclosedremaintrue. SharedNotes nowdocuments133singleposeframes.

## Final completion

Changed catalog validator session 74436 passed with zero errors. Its prior single-sample failure and source-backed correction remain recorded. Final shared manifest verification passed and the current manifest digest matches the report. A1-A4 complete with the limits above.

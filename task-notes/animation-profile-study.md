# Animation profile study — 2026-12-06

Requested: deepen the current Code Vein II investigation into animations, add Wuthering Waves, extract and store animations and reusable profiles for learning.

Scope: local reference library. Source games and active character-editor study stay unchanged. Bulk assets remain in ignored ExternalAssets; no game runtime integration or distribution requested. Preserve failed probes; no retries, timeout increases or skipped tests to obtain a pass.

Acceptance:
- A1: establish installed build identity and animation inventory for both games, with inventory coverage stated.
- A2: store extracted animation clips and necessary skeleton data with source paths and content hashes; verify extraction and distinguish cooked assets from decoded motion.
- A3: derive usable profiles from decoded evidence (duration, sample/frame rates, tracks, root movement, events where available); never substitute name guesses for observed timing.
- A4: provide reproducible tools and readable learning index; independently verify outputs and retain unresolved gaps.

Owners:
- /root/code_vein_animations — running, A1–A3 Code Vein II. Owns Bifrost-Walker/ExternalAssets/CodeVein2/Animations and Saved/Verification/AnimationStudy/CodeVein2.
- /root/wuthering_animations — running, A1–A3 Wuthering Waves. Owns Bifrost-Walker/ExternalAssets/WutheringWaves/Animations and Saved/Verification/AnimationStudy/WutheringWaves.
- /root — running, integration, A4, independent verification, this record. Code checkout C:/Users/davgo/Documents/GitHub/Bifrost-Walker.

Active neighboring chat: Extract Code Vein character editor (01a249f9-20d4-7c00-8a1a-86ff0c4715a0) owns its Continuation directories, REA active native target and Blender/editor resources. This study does not mutate those resources. Existing extraction/tools may be read and copied into owned paths.

Starting evidence: Code Vein II Steam app 2362060, prior build 25298786 at D:/SteamLibrary/steamapps/common/CodeVein2. Prior IoStore inventory and CUE4Parse parser/conversion source available. Current identities must be checked. Wuthering Waves installation not yet established. Roughly 610 GB free on C and 229 GB on D at discovery.

Additional owner: /root/animation_verification owns Saved/Verification/AnimationStudy/Verification; reviews decoder semantics against installed Unreal source and verifies actual worker outputs independently.

Observed progress: Wuthering Waves located at D:/SteamLibrary/steamapps/common/Wuthering Waves, resource patches report 3.7.0. Initial probe mounted three unencrypted config paks; animation extraction remains blocked by encrypted archives while supported local key/config paths are investigated. No Wuthering animation extraction claimed.

Timing review: installed Unreal source uses (NumKeys - 1) intervals over SequenceLength; RateScale multiplies runtime playback rate and does not change source duration. Existing CUE4Parse DTO and legacy converter timing fields do not consistently preserve this. Profiles must retain source length and rate separately and label source sampling versus exported timing. Additive conversion, sparse tracks, root lock and missing montage references need explicit validation, not just parser success.

Status: extraction and profiling incomplete; worker results pending. No animation extraction acceptance claimed.

# Riftlord repository setup

Status: running; waiting for repository visibility, engine foundation and asset policy decisions.
Owner: current coordinating Codex session. No workers or editor operations active.

## Requested outcome

Prepare a UE5 game repository named Riftlord and register it as a new member of this Forge World. Keep source outside the ticket world, following FORGE-REPOSITORIES.md. Heavy assets must stay out of Git; external storage will be selected later.

Game direction: fast third-person anime-styled action RPG; Warframe-inspired procedural dungeon missions; one player with three NPC companions initially, co-op later; gacha-style NPC roster; flexible classes; modular weapon crafting inspired by Bannerlord with Borderlands-like loot variety; clothing, transmog and colors; a fully customizable central fortress in a dark gothic fantasy void.

## Acceptance and work

| ID | Result and verification | State | Evidence / next action |
| --- | --- | --- | --- |
| A1 | Separate Riftlord source repository and correct Forge World membership; verify origins, manifest and private checkout mapping | blocked | User confirmed new member, not registry rename. Await private remote versus local-only decision. |
| A2 | UE project foundation and repeatable setup/build commands; verify using selected installed engine | blocked | Installed Engine/Build/Build.version reports UE 5.8.2. Await C++/Blueprint and platform decision. |
| A3 | Git excludes agreed heavy assets and generated output; verify representative paths with git check-ignore | blocked | Await all binary assets versus designated bulk asset folders. |
| A4 | Forge setup workflow and delivery standards match supported Dark Mechanicus formats; verify loading/validation | ready | Read Forge World instructions, existing standards and forgeSetup.ts schema. Implement after project creation. |
| A5 | Repository records game direction and foundation limits accurately | ready | Product direction above; implementation scope is repository preparation, not the complete game. |

## Verified context

- Registry origin: https://github.com/davgor/Forge-World-davgor.git.
- Existing member directories store tickets, not code.
- Verified DarkMechanicus source origin at C:/Users/davgo/Documents/GitHub/DarkMechanicus.
- Forge World stays on main. Project branches belong in the source checkout.
- No tests or CI reruns to obtain green; diagnose failures before rechecking changed work.

## Pending decisions

1. UE 5.8.2, Windows-first C++ with Blueprint support versus Blueprint-only.
2. Private davgor/Riftlord remote versus local-only.
3. Track gameplay binary assets with designated bulk exclusions versus exclude all .uasset/.umap.

No game source, remote, project registration or engine build has been created yet.

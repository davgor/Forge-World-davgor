# Riftlord repository setup

Status: running; UE 5.9 Preview 2 installing through Epic Games Launcher.
Owner: current coordinating Codex session. No workers or editor operations active.

## Requested outcome

Prepare a UE5 game repository named Riftlord and register it as a new member of this Forge World. Keep source outside the ticket world, following FORGE-REPOSITORIES.md. Heavy assets must stay out of Git; external storage will be selected later.

Game direction: fast third-person anime-styled action RPG; Warframe-inspired procedural dungeon missions; one player with three NPC companions initially, co-op later; gacha-style NPC roster; flexible classes; modular weapon crafting inspired by Bannerlord with Borderlands-like loot variety; clothing, transmog and colors; a fully customizable central fortress in a dark gothic fantasy void.

## Acceptance and work

| ID | Result and verification | State | Evidence / next action |
| --- | --- | --- | --- |
| A1 | Separate Riftlord source repository and correct Forge World membership; verify origins, manifest and private checkout mapping | running | User confirmed new member, not registry rename. Public https://github.com/davgor/Riftlord created; source initialized at C:/Users/davgo/Documents/GitHub/Riftlord. Forge membership registered through the app; project pj_01m94s3b4dcfg07d0fh9v9bcxd; code mapping read back in UI. Remote has no source commit yet. |
| A2 | UE project foundation and repeatable setup/build commands; verify using selected installed engine | running | User selected UE 5.9 for agent tools. C++ foundation with Blueprint support; Windows-first. Preview 2 installation active. |
| A3 | Git excludes agreed heavy assets and generated output; verify representative paths with git check-ignore | running | Gameplay .uasset/.umap use LFS; bulk art/audio/vendor folders and source art ignored; 20 MiB per-file policy. Verification pending. |
| A4 | Forge setup workflow and delivery standards match supported Dark Mechanicus formats; verify loading/validation | ready | Saved and read back Delivery Standards revision 1 through the app. Setup workflow pending final source revision. Automatic onboarding terminal hit provider rate limit and is idle; no grant borrowed or fabricated. |
| A5 | Repository records game direction and foundation limits accurately | ready | Product direction above; implementation scope is repository preparation, not the complete game. |

## Verified context

- Registry origin: https://github.com/davgor/Forge-World-davgor.git.
- Existing member directories store tickets, not code.
- Verified DarkMechanicus source origin at C:/Users/davgo/Documents/GitHub/DarkMechanicus.
- Forge World stays on main. Project branches belong in the source checkout.
- No tests or CI reruns to obtain green; diagnose failures before rechecking changed work.

## Confirmed decisions

1. UE 5.9 Preview 2, Windows-first C++ with Blueprint support; exact engine pin after installation.
2. Public davgor/Riftlord remote.
3. Track small gameplay binary assets with LFS; ignore designated bulk asset folders.

Remote, source scaffold and Forge member created. Game features remain planned. No successful engine build yet. Launcher verification at 93 percent; source policy, PowerShell/Python syntax and engine mismatch rejection passed. Whitespace check initially found trailing blank lines; fixed before passing. Dark Mechanicus CLI reports reader; do not bypass its grant boundary. Project registration and standards will use normal app setup controls if available.

# Chronicle: cult run 2, game dev tooling canvas (2026-11-28)

Magos Dominus. Target: game dev epic `ep_01m7h1qbqx5r4c5dr6np335310` (saved rev 3).

## Tooling incident
`cult_create_worker_type` (dyn_1 Build QA Researcher, dyn_2 Content Researcher, dyn_3 Fact Checker) and the `allow_save` petition
`cp_01m8j2p54khw1fg526j67vsset` were accepted. After that, every `cult_summon_acolyte` call failed with `desktop_unavailable`
("The desktop naming transport is unavailable."), and later `cult_status` failed the same way. Native `dm_call` also rejects any
`project` argument because of a schema defect. I escalated this as incident `3f0fdb5ef4085ef55574b7c12955ed69`, card
`kc_01m8j2tsjm0epyg09pkh5mqmb7`. The repair chat reports a fix in version 0.96.0. This runtime is still on CLI 0.93.0 and still fails,
so the fix is unverified here. No acolyte was ever summoned. The charter's roles were filled by the Magos's own subagents instead,
and the slots therefore remain unreported in the cult record.

## Who did what (subagents standing in for slots)
| Slot / type | Stand-in | Output |
|---|---|---|
| slot_1 general tooling (engine bridges) | EngineBridges | `findings/engine-bridges.md` |
| dyn_1 Build/QA | BuildQA | `findings/build-qa-playtest.md` |
| dyn_2 Content | ContentTools | `findings/content-audio-2d.md` |
| slot_3 animation AI | AnimationAI | `findings/animation-ai.md` |
| slot_4 models and assets | Assets3D | `findings/assets-3d.md` |
| dyn_3 Fact checker | FactCheckEpic | `review/factcheck.md` (3 passes; WRONG items corrected) |
| slot_2 critic | Critic | `review/critique.md` (verdicts, 12 MUST changes, 14 contradictions, D1–D10) |
| slot_5 integrator | Integrator | `integration/proposal.md`, `integration/ops.json` |

## Person decisions (2026-11-28, chat form)
D2: add ambientCG, plus Kenney and Quaternius kits the person drops in. D3: probe first, then Tripo hosted rigging as the default
optional auto-rig; Rigify stays required. D4: vendor Epic's MIT `unreal-mcp` skill only. D6: accept the Unity pipeline skill write
only if it cannot be skipped, with disclosure and uninstall on Revert. D9: telemetry opt-out by default.
Magos decisions: D1 Game QA becomes a sibling epic. D5 adds text hints only for other engines. D7 moves lip-sync to the content
sibling. D8 keeps Kimodo as a probe only. D10 keeps mcp-for-blender as the one Blender MCP.

## Epic result
- Draft applied: `integration/ops-applied.json`, 36 ops plus 1 coverage fix. The draft is at revision 3, validated with no errors and no warnings.
- 27 tickets. New tickets: DM-1171 (asset gate) and DM-1172 (window-scoped engine capture), both in Sprint 2.
- Updated: 22 tickets, the intent, the success criteria, the rationale and all 3 sprints. Sprint 2 gains an entry criterion n3 (Unity Hub/CLI ≥1.1.0, the person's own Unity sign-in).
- 20 implementation tickets now carry structured testCases. Rev 3 had none.
- **Not yet saved**: needs save-permission request `sv_01m8j2r73dt3r7xvhb6c1c5nnx` (Agent access) and the cult `allow_save` petition approved.

## Left to do
1. The person approves the save permission and the petition. The Magos then saves the draft as revision 4.
2. Sibling epics G1 (Game QA) and G2 (Game content toolchain) are outlined in the rev 4 rationale. They are not yet created.
3. Verify repair 0.96.0 in this runtime, then conclude the cult run formally.

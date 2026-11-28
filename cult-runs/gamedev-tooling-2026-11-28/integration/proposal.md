# Integration Proposal: Game Dev Epic (Revision 4 Draft)

**Status:** Research findings arriving; awaiting critic verdicts.
**Last Updated:** 2026-11-28 10:45 UTC

**Magos:** Magos Dominus  
**Integrator:** Acolyte Integrator (slot 5)  
**Base Epic:** Game projects: auto-injected gamedev skills, a Skitarii Artis 3D/animation agent, and animation harvest (ep_01m7h1qbqx5r4c5dr6np335310)

---

## RESEARCH PROGRESS

| Researcher | File | Lines | Status | Priority Findings |
|---|---|---|---|---|
| Acolyte 3D Generation | findings/3d-generation.md | 391 | ✅ COMPLETE | TRELLIS.2 local alt; mcp-for-blender naming; Meshy auto-rig; UniRig confirmed |
| Acolyte Engine Bridges | findings/engine-bridges.md | 106 | 🔄 IN PROGRESS | Methodology visible; verification queue listed |
| Acolyte Animation | findings/animation.md | 51 | 🔄 SKELETON | Sections marked "In progress" |
| Acolyte Build & QA | findings/build-qa.md | 56 | 🔄 SKELETON | Template ready |
| Acolyte Content Tools | findings/content-tools.md | 80 | 🔄 SKELETON | Research initiated |
| Acolyte Asset Pipeline | findings/asset-pipeline.md | 45 | 🔄 SKELETON | Just starting |

**Critic Status:** Monitoring all findings; Summary verdicts table still empty; no ADOPT/TRIAL/REJECT decisions yet.

---

## 3D GENERATION FINDINGS (ACOLYTE 3D GENERATION)

### High-Priority Items Awaiting Critic Verdict

#### 1. TRELLIS.2 as Local Alternative to Tripo (MIT, Open)
- **Finding:** 4B-parameter model, generates 1536³ PBR meshes from single image, Dec 2024, ComfyUI native support as of Aug 2026
- **Epic Impact:** New optional investigation ticket (like DM-652 UniRig)
- **Verdict Awaited:** ADOPT (new DM-66X investigation) or REJECT

#### 2. mcp-for-blender Naming Correction (Critical)
- **Finding:** PyPI package is `mcp-for-blender` v2.3.1+ (renamed from deprecated `blender-mcp`)
- **Epic Impact:** Amendment to DM-645 investigation questions
- **Verdict Awaited:** ADOPT (critical naming fix) or AMEND

#### 3. Tripo Model Version Pinning
- **Finding:** Tripo H3.1 (v3.1-20260211, Jan 2026) is current; "Tripo v2.5" in epic is stale
- **Epic Impact:** Amendment to DM-645 to explicitly pin H3.1; note TripoSG (Feb 2025 paper) lacks released code
- **Verdict Awaited:** ADOPT or AMEND

#### 4. TripoSR as Stale (Superseded)
- **Finding:** TripoSR (Mar 2024) superseded by TRELLIS.2 (Dec 2024, 4B, PBR) and Hunyuan3D-2.1 (Jun 2025)
- **Epic Impact:** Downgrade TripoSR to fallback; upgrade asset sourcing notes in DM-650
- **Verdict Awaited:** ADOPT or TRIAL (amend DM-650 sourcing section)

#### 5. Meshy.ai Auto-Rigging API (New tool)
- **Finding:** Meshy added auto-rigging API (Apr 2025); dual tool (3D + rig) could reduce API cost vs. Tripo+UniRig separately
- **Epic Impact:** New optional evaluation ticket (similar scope to DM-652 UniRig)
- **Verdict Awaited:** TRIAL (new DM-66X evaluation) or REJECT

#### 6. ComfyUI 3D Backend (Local Alternative)
- **Finding:** ComfyUI now native support for TRELLIS.2 and Hunyuan3D (Q2–Q3 2026); local alternative to hosted Tripo
- **Epic Impact:** Optional ticket for investigating local generation (cost/VRAM/speed tradeoff)
- **Verdict Awaited:** TRIAL (new DM-66X investigation) or REJECT

#### 7. UniRig Confirmed for Non-Humanoid (Existing Optional)
- **Finding:** SIGGRAPH 2025 (TOG), MIT, works humanoid AND non-humanoid (animals, vehicles, dragons)
- **Epic Impact:** Validation of existing DM-652 optional ticket; no epic changes needed
- **Verdict Awaited:** CONFIRM (validation of existing decision)

#### 8. Rigify Remains Incumbent for Humanoid
- **Finding:** Template-based, stable, well-known; pairs with auto-weight (manual or UniRig)
- **Epic Impact:** No change; confirms DM-650/DM-652 design
- **Verdict Awaited:** CONFIRM

---

## SUMMARY OF CHANGES AND RECOMMENDATIONS
## 2. Researcher Findings Digest

### Incoming Verdicts
- **Acolyte Engine Bridges:** *Awaiting findings*
- **Acolyte Animation:** *Awaiting findings*
- **Acolyte 3D Generation:** *Awaiting findings*

### Critic Verdicts (Acolyte Critic)
*Awaiting critique.md with ADOPT, TRIAL, REJECT, or AMEND verdicts.*

---

## 3. Per-Ticket Review

| Ticket | Sprint | Current Status | Decision | Notes |
|--------|--------|-----------------|----------|-------|
| DM-636 | 1 | Acceptance | *Pending* | *Verdict awaited* |
| DM-639 | 1 | null | *Pending* | *Verdict awaited* |
| DM-640 | 1 | null | *Pending* | *Verdict awaited* |
| DM-641 | 1 | null | *Pending* | *Verdict awaited* |
| DM-642 | 1 | null | *Pending* | *Verdict awaited* |
| DM-643 | 1 | null | *Pending* | *Verdict awaited* |
| DM-644 | 1 | null | *Pending* | *Verdict awaited* |
| DM-637 | 2 | Acceptance | *Pending* | *Verdict awaited* |
| DM-645 | 2 | null | *Pending* | *Verdict awaited* |
| DM-646 | 2 | null | *Pending* | *Verdict awaited* |
| DM-647 | 2 | null | *Pending* | *Verdict awaited* |
| DM-648 | 2 | null | *Pending* | *Verdict awaited* |
| DM-649 | 2 | null | *Pending* | *Verdict awaited* |
| DM-650 | 2 | null | *Pending* | *Verdict awaited* |
| DM-651 | 2 | null | *Pending* | *Verdict awaited* |
| DM-652 | 2 | null | *Pending* | *Verdict awaited* |
| DM-653 | 2 | null | *Pending* | *Verdict awaited* |
| DM-638 | 3 | Acceptance | *Pending* | *Verdict awaited* |
| DM-654 | 3 | null | *Pending* | *Verdict awaited* |
| DM-655 | 3 | null | *Pending* | *Verdict awaited* |
| DM-656 | 3 | null | *Pending* | *Verdict awaited* |
| DM-657 | 3 | null | *Pending* | *Verdict awaited* |
| DM-658 | 3 | null | *Pending* | *Verdict awaited* |
| DM-659 | 3 | null | *Pending* | *Verdict awaited* |
| DM-660 | 3 | null | *Pending* | *Verdict awaited* |

---

## 4. New Tickets (if any)

*To be added if researcher findings and critic verdicts recommend entirely new work beyond the current 25 tickets.*

---

## 5. Sprint Changes (if any)

*Current three sprints (Sprint 1 skills injection, Sprint 2 Artis agent, Sprint 3 animation harvest) will be retained unless evidence necessitates reordering or new sprints.*

---

## 6. Decisions for the Person

*Only changes that reverse or extend confirmed person decisions (e.g., adding new sprints, replacing tools) will be listed here with options and recommendation.*

---

## Deferred Candidates (if any)

*Long-tail opportunities that did not meet ADOPT/TRIAL threshold, or low-confidence proposals, documented for future consideration.*

---

## Appendices

### Findings Files Referenced
- `/Users/davidgorden/src/Forge-World-davgor/cult-runs/gamedev-tooling-2026-11-28/findings/*.md` (researcher work)
- `/Users/davidgorden/src/Forge-World-davgor/cult-runs/gamedev-tooling-2026-11-28/review/critique.md` (critic verdicts)

### Process Notes
- Integration follows the cult run charter: only ADOPT and TRIAL verdicts are integrated.
- Disagreements with the critic are raised with the Magos over mailbox.
- Changes are cross-checked against confirmed decisions to avoid silent scope creep.
- Final draft will be delivered for Magos review before plan-draft ops are applied.

---

**Last updated:** 2026-11-28 (skeleton)  
**Next step:** Await researcher findings and critic verdicts. Message Magos when complete draft exists.

## Outcome
`node scripts/capture-agent-chat.mjs --out <dir>` produces a PNG per state plus `observations.json` for the epic Agent tab. It needs no person, adds no dependency, and runs on the Windows host.

## Preview page
`preview/epic-agent/` holds `agent.html`, `agent.tsx`, `preview.css` and `vite.config.ts`, copying `preview/inbox/` (which has `inbox.html`, `inbox.tsx`, `preview.css`, `vite.config.ts`). It mounts the real `EpicWorkspace` over `FakeBackend` (`src/renderer/src/epic/__mocks__/fakeBackend.ts`), `fakeOrchestration` and `FakeAgentChat`, seeded from `src/renderer/src/agentChat/__mocks__/agentChatScenario.ts` (from `chatview`). The query string `?state=` picks the state:
- `graph`
- `agent-empty`
- `agent-streaming`
- `agent-tool` (a tool card plus a subagent thread)
- `agent-approval` (the docked card)
- `agent-worker` (a worker thread selected, with the relay note)

The page reaches each state by dispatching **real DOM clicks** after mount (the Agent button, then the agent row), because layout cannot be preset. Once the target state's DOM is present, it writes `<script type="application/json" id="observations" data-ready="1">` containing:
- the View button names in order;
- the computed `font-weight` of the Agent label;
- whether the `Plan graph`, `Plan list` and scorecard nodes are present;
- whether the `Agent chat` region is present;
- `window.__errors` (collected from `error` and `unhandledrejection`).

## Script
**`scripts/capture-agent-chat.mjs`** exports its pure helpers and runs `main()` only when `fileURLToPath(import.meta.url) === process.argv[1]` (pattern: `scripts/deadcode-check.mjs:96`). It:
1. Starts Vite programmatically (`createServer` from the repo's `vite`, root `preview/epic-agent`) on `127.0.0.1` with a free port.
2. Spawns the repo's own Electron (`require('electron')` resolves the binary path; no external Chromium, so it works on Windows) with a new `scripts/capture-agent-chat.electron.cjs`, passing the base URL, the state list and the output dir.
   - The env is copied from `process.env` minus every `ELECTRON_*`, `NODE_OPTIONS`, `DM_SESSION_TOKEN` and `DM_DESKTOP_PIPE` (as `scripts/first-prompt-smoke.mjs:31` does). Otherwise an inherited `ELECTRON_RUN_AS_NODE=1` (set in shells the app launched on Windows; see `terminalEnv.ts:9-11`) starts Electron as plain Node.
   - The env filter is a tested pure helper.
   - The Electron process gets one temp `--user-data-dir`, removed at exit.

**`scripts/capture-agent-chat.electron.cjs`**, for each state:
- opens a `BrowserWindow({show:false, width:1280, height:800, paintWhenInitiallyHidden:true})`;
- loads the URL;
- polls `executeJavaScript` until `#observations[data-ready="1"]` exists, with a 15 s deadline per state;
- reads the observations, then `webContents.capturePage()` → `<out>/<state>.png`.

The parent writes `<out>/observations.json` and exits nonzero, with the reason, when any of these happen: Electron fails to start, a state misses its deadline, `__errors` is non-empty, an observation is missing, or `capturePage()` returns `image.isEmpty()` or a PNG under 10 KB. It never reports skipped. There is a 90 s overall limit, and the temp dirs and the Vite server are cleaned up.

## Tests
New `scripts/capture-agent-chat.test.mjs`. Vitest collects `scripts/**/*.test.mjs` (vitest.config.ts:55); do not change vitest.config or any tsconfig. It unit-tests the pure helpers without launching Electron:
- arg parsing;
- the observation validator, which fails on missing `data-ready`, missing fields or errors;
- the state list.

## Evidence
Run it once on the host and attach `graph.png` and `agent-tool.png` via `add_attachment` (`purpose: evidence`). **Open and inspect them** before submitting. If it cannot launch, report the exact error to the orchestrator; do not work around it.

## Amendments from the Sprint 1 expansion (binding; they extend or replace the text above where stated)

**Integration override (planner): merged state list.** The three amendments below add states. The full list is 17 states: `graph`, `agent-empty`, `agent-streaming`, `agent-tool`, `agent-approval`, `agent-worker`, `agent-tree`, `rail-collapsed`, `chat-rail`, `agent-todos`, `agent-todos-collapsed`, `agent-stalled`, `agent-changes`, `agent-approval-named`, `agent-magos-decided`, `agent-needs-you`, `settings-notifications`. Every count in this ticket and its cover reads 17. Attach and inspect: graph, agent-tool, agent-tree, rail-collapsed, chat-rail, agent-todos, agent-stalled, agent-approval-named and agent-needs-you. The 90 s overall limit becomes 240 s (17 states at up to 15 s each); that is a declared bound, not a timeout raised to pass.

### From the s1-tree drafter
**Requires.** Add `s1-chatrail`.

**States.** The state list grows from 6 to 9:
- `agent-tree`: an active run's orchestrator, seeded from the `tree` scenario of `agentChatScenario.ts` with bindings that resolve through the fake run's attempts and `savedTickets`. The rail is expanded, showing Magos > Acolyte:DM-1 · title (done, under `Finished 1`), Acolyte:DM-2 · title > Inquisitor:DM-2, and Servitor-1.
- `rail-collapsed`: the same, after a real click on `Collapse Epic agents`.
- `chat-rail`: a second preview mount, `?state=chat-rail`, rendering a standalone `<AgentChat rail="toggle">` over `FakeAgentChat` with the `tree` scenario. It clicks `Agents`, then the `Inquisitor:DM-2` node.

The existing `agent-tool` and `agent-worker` states now show the tree in the right rail.

**Observations.** Each state's observations add:
- `railWidth` (the `Epic agents` or `Chat agents` aside's `getBoundingClientRect().width`, or null);
- `railRightOfStage` (the rail's left edge ≥ the stage's right edge minus 1);
- `treeRows` (`[{name, level, expanded, selected}]` from the treeitems).

The validator fails `agent-tree` unless `railWidth` is 280±1; `rail-collapsed` unless it is 40±1; and any agent state where `railRightOfStage` is false.

**Evidence.** Additionally attach `agent-tree.png`, `rail-collapsed.png` and `chat-rail.png`.

**Criteria.** Criterion 1 changes "each of the 6 states" to "each of the 9 states". Criterion 3 changes "Two captured PNGs" to "graph.png, agent-tool.png, agent-tree.png, rail-collapsed.png and chat-rail.png".

**Acceptance cover.** It becomes "all 9 PNGs".

### From the s1-todos drafter
In **Preview page**, ADD states: `agent-todos` (the orchestrator selected with the `todos` scenario: card expanded with two phases, a blocked row and a busy activity line `Working … · Bash`), `agent-todos-collapsed` (same list, header collapsed by a real click on the To-dos header, showing the in-progress activeForm), `agent-stalled` (the `stalled` scenario under a fixed `ClockContext` clock 31 s after the last event, showing `No activity for 31s` and Stop) and `agent-changes` (a worker thread selected from the `changes` scenario, with the Changes card listing its files). Each is reached by real DOM clicks after mount. ADD observations: the To-dos header text, the number of rendered task rows, whether the task list's `scrollHeight > clientHeight` (more than ~5 rows), whether the active row's bounding box lies inside the list's bounding box, the activity line text, and the Changes header text. ADD to the validator: these observations are required for their states, and `agent-todos` must report the list scrolling and the active row visible. Change the first acceptance criterion's count from 6 states to 10. In **Evidence**, ADD `agent-todos.png` and `agent-stalled.png` to the attached and inspected PNGs. ADD requires: `s1-todocard`, `s1-activityline`, `s1-changescard`.

### From the s1-approvals drafter
Add `s1-needsyou`, `s1-decisionrecord` and `s1-settingsform` to requires.

Add states to `?state=` and to the script's state list:
- `agent-approval-named`: the docked card for a worker approval, headed `Acolyte:DM-442 wants to run: npm test`, with `The Magos asks you: …`;
- `agent-magos-decided`: a transcript approval record reading `Asked by Acolyte:DM-442` and `Denied by the Magos`, with its reason;
- `agent-needs-you`: the agent rows with amber dots on a worker row and on its collapsed parent, and the header `2 needs you`;
- `settings-notifications`: `NotificationSettings` mounted alone over `FakeDm` with the defaults.

The states are seeded from `agentChatScenario.ts` with callsigns and arbitration states.

Add to observations:
- the card heading text;
- the needs-you header text;
- the number of badged rows;
- for the settings state, the accessible names of the controls.

The validator fails when any of them is missing. Update the acceptance criterion to 10 states. The evidence also attaches `agent-approval-named.png` and `agent-needs-you.png`, opened and inspected.

## Final red-team fixes (binding; where a fix contradicts text above, the fix wins)

**Fix 1 [blocker]** s1-chatrail was never given an integration override. It still uses the dropped binding design and a helper that does not exist, and it would name any orchestrator chat 'Magos'.

**Required change:** Add to s1-chatrail: 'Integration override (planner): there is no bindings input. The root name is `rootCallsignOf(chat)`, and subagent names come from the `callsign` that main stamps on each thread item, formatted with formatCallsign. AgentChat takes `chat: Pick<ChatRecord,"role"|"runId">` instead of `role`. The `tree` scenario stamps `callsign` on every thread item: Acolyte DM-1/DM-2 ticketVerified:false, Inquisitor DM-2, and {role:"Servitor",ordinal:1} for `look around`.' Add to s1-callsign: export `rootCallsignOf(chat:{role,runId?}): Callsign|null`, which is resolveCallsign's main-thread branch, as the one helper the renderer may call. Change the l.939 and l.1479 overrides to use rootCallsignOf. In capture's tree amendment, replace 'with bindings that resolve through the fake run's attempts and savedTickets' with 'with stamped callsigns (ticketVerified:true for DM-1/DM-2) whose titles come from savedTickets by key'.

**Fix 13 [minor]** Stale counts remain in the criteria, and the declared overall bound is smaller than the stated per-state budget.

**Required change:** Change criterion 3 to 'graph, agent-tool, agent-tree, rail-collapsed, chat-rail, agent-todos, agent-stalled, agent-approval-named and agent-needs-you PNGs are attached and were inspected'. Change the bound to '300 s overall (17 × 15 s plus server and Electron start), a declared bound'. Strike the 9- and 10-state counts in the amendments.

---
Read the epic intent's **Design** section first. It fixes the module layout, the contract names and the security rules every ticket follows. Base commit `3e5597a4`.

**Execution host.** This epic executes on a **Windows** machine with a full install of the app. Code, scripts and tests must work on Windows first and stay POSIX-safe:
- use `path.join`, never `/`-joined paths;
- remember CRLF;
- remember `.cmd` shims;
- `processTree.ts` already kills with `taskkill /t /f`.

**Ada.** Do not copy code from Ada (`onebrief-harness`): it is a private company repository and is probably absent on the execution host. Its protocol facts are summarised in the `proto` ticket.

**Targeted checks** (the full Definition of Done runs once, at the sprint acceptance):
- `npx vitest run <each test file you touched>`
- `npm run typecheck`
- `npm run lint`
- `npm run deadcode` if you add or remove exports.

A deadcode finding for an export that a later ticket of this epic consumes is expected: list it in your evidence with the consuming ticket ref, and do not add it to `.tsprune-ignore`. Remove any export that no ticket consumes.

**Flakes are failures.** A check that fails and then passes on a rerun has failed; find the cause. Never raise a timeout or add a retry to make a check pass.


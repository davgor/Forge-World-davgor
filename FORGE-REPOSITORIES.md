# Forge World repositories

<!-- darkmechanicus:forge-repositories:v2:start -->
## Repository checkout instructions

This Forge World stores tickets, plans and history. Its project folders are ticket stores, not source-code checkouts.

Read forge-world.json: each projects entry names the ticket folder in folder and its GitHub clone URL in repository. Read the current manifest whenever projects change.

Obtain a repository only when the task needs its code. Reuse a local checkout after verifying its Git origin matches the repository URL.

A project may record a machine-local checkout in <ticket folder>/.darkmechanicus/local/source-checkout.json as {"checkout":"absolute path"}. That hint is private to this computer and may be absent or stale.

If no matching checkout exists, choose a new code directory outside the Forge World and clone the repository there. Never clone into or overwrite a ticket folder. Use the existing Git authentication; do not put credentials in URLs or in this world.

After cloning, keep code edits and code tests in the code checkout, and use the ticket folder for Dark Mechanicus commands. Follow the code repository’s own setup instructions. Record the checkout only in the machine-local source-checkout.json, never in the portable manifest.

Opening this Forge World does not download every code repository. The agent clones only the repositories needed for the current task.

Keep this Forge World repository on main. Do not create or switch ticket-world branches. Feature branches and worktrees belong in the code checkout; the desktop commits, pulls and pushes this world on main.

Read `forge-recipes.yaml` at the Forge World root for the portable recipe book. For each project, read `<member>/.darkmechanicus/knowledge/forge-setup/guide.md` and `<member>/.darkmechanicus/knowledge/forge-setup/workflow.yaml` for its setup requirements and ordered steps.

If the workflow is missing or stale, use Prepare with agent or Open onboarding in Dark Mechanicus. That project conversation covers both the setup workflow and Delivery Standards.

A configured workflow records agreed steps. Verify the environment on this computer in the separate code checkout. Wait for the user to choose Run setup before executing the steps.
<!-- darkmechanicus:forge-repositories:end -->

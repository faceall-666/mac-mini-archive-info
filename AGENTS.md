
<!-- AI-GOVERNANCE-START -->
## AI governance — Owner policy
1. Silent timestamp gate: at session start read `docs/ai-governance/TECH-RADAR-STATE.json`.
   If `now < next_due_utc`, start the Owner task immediately: no radar, version probes or side research.
   If due, run `weekly-tech-radar` once with its concurrency guard and advance the date by exactly 7 days.
   An explicit Owner radar request bypasses only this timestamp gate. Missing state permits one bounded initialization.
2. Model economy: delegate scans to Claude `fast-scout` (Haiku/low), Codex `fast_scout` (gpt-6.2-sol/low).
   Use Claude `feature-builder` (Sonnet/medium), Codex `feature_builder` (gpt-6.2-sol/medium) for daily code/UI/tests.
   Reserve Claude `blind-reviewer` (Opus/high), Codex `blind_reviewer` (gpt-6.2-astra/high) for final review,
   architecture and cross-service failures. Never use high/max for scouting or routine direct edits.
   `max`, `xhigh`, `ultra` and any higher-cost model tier require an explicit Owner request.
   Respect actual model availability; report unavailable routing instead of silently escalating cost.
3. Clean modernization: within a file already in the Owner task, improve a clearly obsolete local pattern
   only when behavior stays in scope and affected tests prove it. No opportunistic cross-file rewrites,
   dependency replacements or new skills mid-task: propose them in `UPGRADE-INBOX.md` (maximum 5).
4. Independent verification: before code/visual delivery, read `quality_gates` and run the applicable
   local gates after inspecting their commands; never run deploy, migration, live-send or paid commands as QA.
   Give an independent reviewer the diff, raw test results and actual screenshots for visual 1:1 review.
   Report blocked/unrun gates honestly. Never call self-confidence or another agent's summary verification.
   Governance-only changes use governance validation; do not start unrelated full builds or live checks.
5. Two-strike rule: after two consecutive failures on the same technical/visual/test/simulator problem,
   stop repeating and guessing. Spend at most 90 seconds checking official known issues, installed versions,
   newer standard APIs and relevant specialized skills; this targeted diagnosis is not a weekly radar run.
   Apply an in-scope standard feature or non-breaking local QA-tool fix and verify it, subject to project gates.
   A core package/Podfile/DB/Auth SDK upgrade needs an Owner-approved 3-line brief:
   two-failure cause; exact proposed version with official evidence; expected impact. Await approval.
This block grants no production, credential, billing or send authority. Preserve all project safeguards.
These are persistent instructions, not a claim to hot-swap running agents or override platform permissions.
<!-- AI-GOVERNANCE-END -->

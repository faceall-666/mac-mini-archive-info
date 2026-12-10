---
name: weekly-tech-radar
description: Run the project's bounded weekly technical radar only when TECH-RADAR-STATE.json is due or the Owner explicitly requests it; do not run during ordinary tasks before the due date.
---

# Weekly technical radar

Resolve the current repository root; use its `docs/ai-governance/TECH-RADAR-STATE.json` and
`docs/ai-governance/UPGRADE-INBOX.md`. Global installation is a fallback skill, not a shared project clock.
Do not scan unrelated repositories, credentials, agent memory or sessions.

## Anti-loop gate (mandatory)
Read only the state first, using timezone-aware UTC. If `now < next_due_utc`, return immediately
without CLI probes, browsing, delegation or side research, unless the Owner explicitly invoked this radar.
The five-rule governance block in AGENTS.md/CLAUDE.md remains applicable to the Owner's actual task.
If state is absent, initialize once from real manifests; never copy another project's stack or gates.

## One due run
1. Acquire a short local atomic `mkdir` lock under `docs/ai-governance/.radar-run.lock`.
   Record start/expiry metadata (maximum 90 seconds). If held, skip this run and continue the Owner task.
   Re-read the state after acquisition; if a peer advanced it, release only your own lock and return.
   Do not steal a live lock; an expired lock needs verified stale ownership before recovery.
2. Snapshot UTC once. Atomically reserve `next_due_utc = snapshot + 7 days` immediately to prevent
   repeat runs, keeping the previous `last_checked_utc` until the bounded check completes.
   Mark run status `in_progress`; finally record success/partial and actual coverage, never fabricate completion.
   On completion set `last_checked_utc` to that same start snapshot, keeping the exact 7-day interval;
   record the actual completion time separately as `checked_completed_utc`.
3. Within 90 seconds total, inspect local `claude --version` / `codex --version` if available and the
   repository's manifests, script definitions, test tools, existing skills and obsolete local patterns.
   Read official sources: https://code.claude.com/docs/en/whats-new and
   https://developers.openai.com/codex . Follow their official changelog/config/skills links as relevant.
   Prefer a read-only economic scout; use no paid model invocation merely to test availability.
4. Maintain at most 5 high-return proposals in UPGRADE-INBOX.md. Each proposal needs real current
   evidence, the newer alternative and official source, a qualified time/cost/quality benefit, and
   `بانتظار اعتماد المالك`. No invented savings percentages, stale version claims, or silent upgrades.
5. Record real `project_name`, `detected_stack`, all existing applicable `quality_gates` with command/source/risk
   (no silent truncation), local `active_cli_versions`, the start UTC `last_checked_utc`, and reserved `next_due_utc`.
   Publish files with atomic replacement; release your own lock in finally, even after a partial run.
   Do not delay or replace the Owner's task. No builds, installs, DB writes, sends, workflows or deployments.

## Two-strike update and tooling check
After two consecutive failures on the same technical, visual, simulator or test problem, stop retries
and guesses. Run one targeted diagnostic for at most 90 seconds against official known issues,
installed tool/library/CLI versions, newer standard APIs and relevant specialized skills.
This diagnostic is separate from the weekly radar and does not change its clock.
Apply only an authorized, in-scope standard feature or non-breaking local QA-tool fix and prove it by tests.
For a core dependency (`package.json`, Podfile, DB/Auth SDK) change, provide exactly three lines:
two-failure cause; proposed exact version and official fix evidence; expected impact. Await Owner approval.

## Model and review discipline
Scouting: Haiku/low or gpt-6.2-sol/low, read-only. Implementation: Sonnet/medium or gpt-6.2-sol/medium.
Independent final review/architecture/cross-service diagnosis: Opus/high or gpt-6.2-astra/high.
No max/xhigh/ultra or highest-cost escalation without explicit Owner request. Missing model support is a
reported limitation, not permission to substitute a more expensive tier. Preserve personal/provider settings.
Before delivery, validate governance files and references; for product work run applicable recorded gates
and obtain an independent review of raw evidence. Never label unrun gates passed.

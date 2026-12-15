# Refresh the agent usage snapshot

The [December report](agent-usage.md) combines metadata from two computers. Collect each local store in read-only mode. Use the same cutoff on both hosts. Keep all per-session data private, including pseudonymous identifiers.

1. For T3 Code v2, count distinct run IDs, thread IDs and local start dates across both machines. Group provider account variants by tool before comparing them. Use the query below to verify the delegation counts on each host.
2. Check for duplicate run and subagent IDs between hosts before adding counts. If there are duplicates, count each ID once and investigate conflicting records. Never sum provider sessions and T3 runs.
3. Refresh the retained provider counts with the definitions in the report. Record the date of the counter readings. Codex counters can change while a thread runs.
4. Update the report and the README together. Check the totals against the month and tool tables, then run `python3 scripts/check_profile_claims.py`.

```sql
WITH pairs AS (
  SELECT s.subagent_id, s.run_id,
    CASE r.provider WHEN 'codex_poteto' THEN 'codex'
      WHEN 'claudeAgent_work' THEN 'claudeAgent' ELSE r.provider END AS parent,
    CASE s.provider WHEN 'codex_poteto' THEN 'codex'
      WHEN 'claudeAgent_work' THEN 'claudeAgent' ELSE s.provider END AS child
  FROM orchestration_v2_projection_subagents s
  LEFT JOIN orchestration_v2_projection_runs r
    ON r.run_id = s.run_id AND r.thread_id = s.thread_id
  WHERE s.origin = 'app_owned' AND s.started_at < :cutoff_utc
)
SELECT COUNT(DISTINCT subagent_id) AS delegations,
       COUNT(DISTINCT run_id) AS parent_runs,
       COUNT(DISTINCT CASE WHEN parent <> child THEN subagent_id END) AS switches,
       SUM(parent IS NULL OR child IS NULL) AS unresolved
FROM pairs;
```

Bind `:cutoff_utc` as an ISO timestamp with milliseconds and a trailing Z. Check that the unresolved count is zero before reporting a percentage.

The May scripts `generate_ai_dashboard.py` and `generate_profile_fact_audit.py` reproduce the earlier single-machine approach. They count Cursor ACP metadata and omit T3. Their output is historical and can include private project names.

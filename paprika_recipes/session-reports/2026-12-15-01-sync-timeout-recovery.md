# Paprika sync timeout recovery —15 December2026

## Request and starting evidence

Owner reported Paprika was no longer syncing. Standing requirements: one-way cloud reads, six-hour schedule, no credentials in chat/Git, and retain the full current library until a complete validated replacement succeeds. Follow the session-report/document/commit/push standing order.

Canonical Addons checkout was clean on main at6c2e06d (housekeeping merge), unlike the historical November feature-branch handover. An isolated worktree/branch was created at /private/tmp/paprika-sync-recovery-20261215, branch codex/paprika-sync-recovery-20261215, based on main; the canonical checkout was not switched or changed. Paprika source/runtime version0.3.2, installed local_paprika_recipes, internal hostname local-paprika-recipes. No host port enabled.

Authenticated topgallant_kiosk/recipes status showed last successful snapshot2026-11-26T11:11:02.603163+00:00, count2,213, cloud phase error and generic “Could not reach Paprika securely. Will retry automatically.” Saved cloud mode,360-minute schedule and credential presence were confirmed with field projection only; no credentials were displayed. App was started. The retained library was readable despite stale sync.

## Access and diagnosis

Consulted the Home Assistant best-practices guide and backup reference. New HA-MCP app inventory and websocket escape hatch work. App ingress proxy is unavailable because the optional ha_mcp_tools component is absent; no component was installed and no unauthenticated port was opened. The existing authenticated HA Terminal was used for scoped network diagnostics.

UTC clock, DNS and verified HTTPS to paprikaapp.com, www.paprikaapp.com and s3.amazonaws.com succeeded in the SSH app environment. Restarted only Paprika Recipes via ha_manage_app; it authenticated/read the index and reached25/2,243, then failed again without replacing the2,213-recipe library. This ruled out a simple stalled process; it did not establish a certificate error.

Read-only dry-run diagnostics use the same adapter and saved credentials privately on HA, expose only request hosts/types/counts, and substitute a Store whose replace() reports a would-publish count without writing the live database. Existing cached recipe/hash/photo data is read through the private local recipe API. A wrapped cause identified TimeoutError from www.paprikaapp.com, not a sign-in, photo-format or certificate-verification rejection. No full recipe URLs, recipe contents, credentials or tokens belong in this report.

Community reverse-engineering notes describe temporary IP blocking that can look like connection failure: https://gist.github.com/mattdsteele/7386ec363badfdeaad05a418b9a1f30a . This is a possible contributing mechanism, not a proven diagnosis of this account/network. The directly observed fault is repeated cloud API timeouts.

## Prepared recovery0.3.3

- Transient GET connection/timeouts and HTTP408/500/502/503/504 get at most3 attempts with5/15-second pauses.
- API GET timeout60seconds; photos and sign-in30seconds. Only authenticated API reads are paced, at least2seconds apart, to avoid catch-up bursts.
- No automatic sign-in POST replay; no retries/bypass for certificate verification,401 or429. Existing Retry-After handling remains.
- Errors distinguish timeouts/certificates without exposing remote bodies or credentials. Retry logs contain generic attempt counts only.
- No Store/schema change: full download, normalisation, final index/category rechecks and one transaction still precede replacement. Six-hour scheduling unchanged.
- Changes in cloud.py, tests/test_cloud.py, config.yaml/Dockerfile version fields, README/CHANGELOG and this report/index.

27 importer/API/cloud tests pass, including transient recovery, retry bound/redaction, non-replayed sign-in, certificate protection, transient HTTP, auth/rate-limit handling, read pacing/photo credential isolation and the existing failed-download/database-rollback tests. Metadata/release check and git whitespace check pass before final commit. Test invocation is from paprika_recipes: PYTHONDONTWRITEBYTECODE=1 python3 -W error::ResourceWarning -m unittest discover -s tests -q.

## Runtime validation and recovery

The retry-enabled read-only trial recovered from multiple transient timeouts and completed validation of 2,241 recipes. This trial did not publish or modify the library. At 19:08 UTC the final source was staged successfully; the exact rollback directory is `/config/topgallant-backups/paprika-recovery-20261215T190838Z`. Store reload completed successfully. HA-MCP app update then completed successfully; safe metadata confirmed installed version 0.3.3, started, with sync_minutes 360. The first live refresh started downloading against a 2,243-entry index. Full publication remains to be verified below.

Pre-edit source staging is hash-guarded against the exact canonical0.3.2 baseline and retains old files under /config/topgallant-backups/paprika-recovery-<UTC>. Only cloud.py, config.yaml and Dockerfile are staged. No database migration, credential changes, exposed ports, protection-mode changes, HA core restart or kiosk/frontend changes are required. Source restoration plus a local-app rebuild is the narrow rollback; do not restore unrelated HA state.

Temporary diagnostic files are under /tmp/paprika-recovery and /tmp/paprika-*-20261215.py on HA. They contain code only and read options privately at runtime; A background-log trial was proposed but not relied upon; foreground terminal completion provided the dry-run evidence. No private database/export/photo was copied to Mac or Git. New code/worktree paths are on this Mac under /private/tmp as stated above.

Resume: read AGENTS, this report, README, repository policy, Git status and actual safe app status. Check phase/source/refreshed/count through the authenticated websocket. Verify installed version and360minutes with projection, never dump full options. A prepared source update requires an actual successful app update and full cloud publication before being called repaired. Do not change Paprika recipes merely to test, or bypass TLS/security protections.

## Handover status

Version 0.3.3 is deployed and started. The live catch-up refresh progressed beyond the previous failure to at least 125/2,243 index entries. Last observed published library is still the complete 2,213-recipe snapshot dated 26 November; the old error remains visible while a replacement is downloading. A successful publication is **not yet verified**. The independent read-only trial validated 2,241 recipes end to end. The six-hour interval remains 360 minutes. Reducing daily checks was discussed but not applied: it would not address failures within a refresh; bounded retries and pacing address those directly.

27 tests, metadata validation and whitespace checks passed again after source deployment. No kiosk frontend changes or new dependencies. This branch is intended for review; main has not been merged. Before calling the live recovery complete, inspect authenticated `topgallant_kiosk/recipes` action `status`: require a new December timestamp, error null, idle/completed phase and the expected complete collection. If downloading, allow it to finish; do not repeatedly restart or run concurrent trials. If it fails, inspect only safe error/cause fields and preserve the snapshot. No credentials or recipe edits are needed from the owner at this point.

This report and source changes are committed together on `codex/paprika-sync-recovery-20261215`, based on `6c2e06d`; final commit/push result is reported in chat. Runtime publication remains the outstanding verification.

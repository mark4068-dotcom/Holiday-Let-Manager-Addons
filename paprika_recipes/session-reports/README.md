# Session reports and recovery

At the end of every Paprika Recipes session, write a recovery-oriented report, update the relevant repository documents, and commit and push project changes. This is the user's standing instruction, recorded in [`../AGENTS.md`](../AGENTS.md).

## Latest handover

[15 December2026 — cloud API timeout recovery](2026-12-15-01-sync-timeout-recovery.md)

Resume point: recovery 0.3.3 is installed, with bounded read retries and pacing. A read-only trial validated 2,241 recipes. First live catch-up refresh is still downloading; successful publication remains unverified and the complete 2,213-recipe snapshot is retained. Six-hour schedule unchanged; 27 tests pass. Repair branch `codex/paprika-sync-recovery-20261215`; canonical main checkout unchanged.

## Earlier handover

[10 November 2026 — cloud connection, photo compatibility and safe publication](2026-11-10-07-cloud-connection-and-photo-compatibility.md)

Resume point: add-on0.3.2 and native panel0.27.2 are live. Full first and repeated cloud publication verified:2,193 recipes,50 categories,1,373 photos,2 favourites; six-hour interval saved/active. Existing library remains until complete successful replacement.20 companion tests pass. Actual owner-approved edit/deletion propagation and physical touchscreen review remain.

## Earlier handover

[10 November 2026 — cloud sign-in check](2026-11-10-06-cloud-signin-check.md)

Resume point: cloud mode is now selected, but Paprika rejected sign-in before returning a token. The previous 2,193 exported recipes remain available. Awaiting corrected private credentials and restart before another check.

## Earlier handover

[10 November 2026 — one-way cloud sync installed for testing](2026-11-10-05-one-way-cloud-sync.md)

Resume point: 0.3.0 installed and 17 fixture tests passed; existing 2,193 recipes verified through HA in export mode. Awaiting private Paprika sign-in for actual cloud verification. Read the latest report before changing installation or credentials.

## Earlier handover

[10 November 2026 — live HA and Topgallant deployment](2026-11-10-04-live-deployment.md)

Current resume point: local app0.2.1 and native page0.27.1 deployed and verified through live HA; Pi browser refreshed. Awaiting owner physical touchscreen acceptance.

## Earlier handovers

[10 November 2026 — recipe card thumbnails and author/source](2026-11-10-03-recipe-card-metadata.md)

Current resume point: card refinement verified locally; companion0.2.1 and Topgallant0.27.1 await live deployment.

## Earlier handovers

[10 November 2026 — companion optimisation and Topgallant native page](2026-11-10-02-topgallant-touchscreen.md)

Current resume point: actual export imported successfully; native Topgallant page and companion0.2.0 validated locally, not deployed. See the report for source branches, tests and deployment gates.

## Previous handover

[10 November 2026 — Initial build, HLM migration and standing instructions](2026-11-10-01-initial-build-and-hlm-migration.md)

Current resume point: project implementation is pushed on `codex/paprika-recipes`; awaiting the user's full Paprika 4 export in the canonical `paprika_recipes/imports` folder. Real-export and Home Assistant validation are pending. Nothing has been merged or deployed. No preview server was left running.

Read the latest report, project README and repository policy, then confirm actual Git/runtime state before resuming. Reports are historical snapshots. Never put recipe contents or credentials into a report.

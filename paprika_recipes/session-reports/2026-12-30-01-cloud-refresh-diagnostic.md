# Paprika Cloud refresh diagnostic — 30 December 2026

## Objective

Investigate the Topgallant kiosk's **Cloud sync failed** warning while preserving
the last successful recipe collection.

## Findings

The Paprika app was running and serving the retained 2,241 recipes. Its last
successful cloud refresh was 28 December 2026 at 13:44. The native Paprika app
on the Mac was reported by the owner to sync successfully.

The existing app exposed only a generic fallback for unexpected exceptions. A
credential-safe diagnostic was added to record the refresh stage, safe exception
class and (for recipe-detail failures) the item position. It never records
credentials, tokens, response bodies, recipe IDs or recipe contents.

After deployment and two controlled retries, both attempts failed consistently
with `CloudError: Could not reach Paprika securely. Will retry automatically.`
The final diagnostic identified the failure at `recipe_detail_77` while fetching
the 77th recipe detail from Paprika's cloud API. The collection remained intact;
no partial snapshot was published.

This rules out a crashed app, a damaged local database and a simple dashboard
rendering issue. It points to a repeatable server-side request/network problem
at one cloud recipe-detail request (or a Paprika response/endpoint condition that
the current client reports as a secure connection failure). The Mac OEM app
working does not prove the add-on request path is equivalent.

## Changes and deployment

- Added `Store.sync_diagnostic` and staged, credential-safe diagnostics in
  `recipe_dashboard/cloud.py`.
- Bumped the app to 0.3.4.
- Ran all 20 Paprika tests successfully.
- Deployed the four-file build to `/addons/paprika_recipes` on live HA.
- Supervisor update completed successfully for `local_paprika_recipes`.
- Verified the live status endpoint during both retries.

No credentials, recipe files, database contents or dashboard configuration were
changed. The previous 2,241-recipe collection remains the active fallback.

## Resume / next step

The next fix should make the cloud client retry transient detail requests with a
bounded backoff, and/or compare the exact request at position 77 with Paprika's
OEM traffic before changing the importer. Do not discard the retained collection
or switch to export mode without owner approval. The diagnostic commit is on
branch `codex/paprika-cloud-diagnostics`; direct push to protected `main` was
rejected pending required checks.

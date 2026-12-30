# Skipped recipe logging — 30 December 2026

The owner requested identifying information for malformed cloud records and a GitHub push. Version 0.3.6 logs JSON events with name, UID, position, UTC timestamp and a bounded validation reason. No recipe body or credentials are logged. Logs remain private.

The previous live refresh passed position 77 with one skipped record. Its name was not recorded. The new version has local test coverage for safe logging. Installation and a subsequent cloud refresh are needed to see the actual record in the app log. No cloud recipes were edited or deleted.

Source branch is `codex/paprika-cloud-diagnostics` (previous commit `c21c029`). Run `python3 -m unittest discover -s tests -q` from `paprika_recipes` and check the app log after updating. The previous live build was 0.3.5. The default branch requires protected checks, so review and merge the branch before refreshing the HA store if it is not already merged.

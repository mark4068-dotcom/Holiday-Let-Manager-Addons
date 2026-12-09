# Repository housekeeping — 9 December 2026

Owner authorised publishing the existing root `.gitignore` addition
`node_modules/`. This excludes generated dependencies at any depth; package and
lock files stay tracked. Previously seen untracked dependency folders were already
absent before this cleanup. This chat did not delete them or change dependencies.

No runtime files, versions or deployments changed. Coastal Water Watch remains
untouched pending licence. Verified ignore behaviour with `git check-ignore` and
reviewed whitespace; repository metadata checks were run separately. Remove the
ignore rule in a scoped Git revert to undo. No production action is required.

Validation completed: repository JSON/workflow/release-version checks pass using
PyYAML6.0.3 in an isolated temporary environment. Relative Markdown links,
obvious credential-pattern review and `git diff --check` pass. Runtime/container
tests were not repeated for these documentation/ignore-only changes.


## Requested full test follow-up and protected branch

Direct main push was rejected because required checks must pass; published the
commit on `codex/repository-housekeeping-20261209` and opened PR47:
https://github.com/mark4068-dotcom/Holiday-Let-Manager-Addons/pull/47 .
Initial branch Repository checks run48364923013 completed successfully, including
Linux/container jobs. No bypass or merge was performed.

Local results: Sheets/ICS112 passed plus3 subtests; first sandbox attempt had9
port-binding permission failures, all passing on authorised unsandboxed rerun.
Guest guide26, guide Sheets10 and recipes20 unittests pass; watchdog passes.
Calendar JavaScript22 pass; ferry13 pass/1 Linux-only skip; emoji/Markdown/usage
client scripts pass. npm ci used existing lockfiles; generated folders remain
ignored. Local Docker socket is sandbox-restricted; CI provides container checks.

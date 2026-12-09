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

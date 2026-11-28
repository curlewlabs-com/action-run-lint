# Contributing

Thanks for your interest in improving `action-run-lint`. The bar for a change is
whether it keeps the lint failing closed: a step it cannot read is a finding,
never a pass. An action it misjudges, a sharper message, and clearer docs are
all welcome.

## Reporting a file it gets wrong

Include the smallest `action.yml` that shows it, what the lint printed, and what
you expected.

## Running the checks

These are the checks CI runs on every push and pull request:

```sh
python3 -m unittest discover -s tests -t .
python3 -m pip install -r requirements-dev.txt
mypy
```

CI's `baseline` job also runs the formatting and lint checks every Curlew Labs
repository shares (ruff, shellcheck, actionlint and others) through the
[ci-baseline](https://github.com/curlewlabs-com/ci-baseline) action.

## Conventions

- **Tests ship with the change.** A bug fix or a feature includes a test in the
  same pull request. A test that guards a failure mode says which one.
- **Fail closed.** A step the lint cannot read is a finding, with the reason.
- **One accepted call.** The plain call and its `exec` twin, which a script
  needs to receive the runner's cancel signal, are the only forms. A new form,
  like an option, is added only for a user who cannot use the lint without it.
- **Read the parsed document.** The command parses actions with `yq`. Library
  callers supply parsed documents to the judge.
- **Standard library only for the judge.** The command also needs `git` and
  `yq` to discover and parse files.
- **The action's steps call scripts.** Each `run:` in `action.yml` is one call
  of an executable file in this repository, so shellcheck reads all of the shell
  the action runs.
- **Pin dependencies exactly.** An action reference is its release's commit SHA
  with the version beside it, since a tag can be moved. The tools in
  `requirements-dev.txt` are exact versions. Renovate proposes their updates. A
  pin written inline needs a `# renovate:` comment above it saying what the
  literal is.
- **Comments explain why, not what.**
- **Keep tracked text ASCII.**

## Submitting

Keep each pull request focused on one change, make sure the checks pass, and
describe the why in the pull request body. CI must be green before merge.

## Releasing

A patch or minor release needs no approval: whoever cuts it follows the steps
below in order, on a `main` commit whose required checks have passed. A major
version, a 1.0, or a minor before 1.0 that changes an interface consumers use
needs the maintainer's explicit approval before its tag is pushed.

Every release gets a fixed `vMAJOR.MINOR.PATCH` tag. The repository blocks
updates and deletions of those tags, and publishing the GitHub Release makes the
tag immutable.

1. Bump `version` in `pyproject.toml` and merge that to `main`.
2. Tag the merge commit `vMAJOR.MINOR.PATCH` and push the tag.
3. Near the top of `notes.md`, add an `## Install` section with the command
   below. Replace `<tag>` with the exact release tag, including its `v` prefix.

   ```sh
   pip install 'git+https://github.com/curlewlabs-com/action-run-lint@<tag>'
   ```

4. Publish with `gh release create vMAJOR.MINOR.PATCH --verify-tag --notes-file notes.md`.

## License

By submitting a contribution for inclusion in this project, you agree that it
is licensed under the MIT and Apache-2.0 licenses, as the README's License
section describes, without any additional terms or conditions.

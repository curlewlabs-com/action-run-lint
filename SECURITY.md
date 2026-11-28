# Security Policy

## Reporting a Vulnerability

If you discover a security vulnerability in this project, please report it
privately via
[GitHub's security advisory feature](https://github.com/curlewlabs-com/action-run-lint/security/advisories/new).

Do not open a public issue for security vulnerabilities.

## Scope

The lint analyzes composite actions and checks that their scripts exist and are
executable without reading or running those scripts. Library callers own file
discovery and parsing and supply the checkout, action path, and parsed document.
The security surface includes:

- **The command's `git` and `yq`.** The command uses the first of each on
  `PATH`, trusted the way `python3` is. It passes paths and options as
  arguments. `yq` reads the repository's tracked action files or the paths
  named on the command line.
- **A false clean.** A step the lint passes that still holds inline shell or an
  expression in its `run:` is a defect in what the lint promises. Report it as a
  bug, or privately if you think it matters more than that.

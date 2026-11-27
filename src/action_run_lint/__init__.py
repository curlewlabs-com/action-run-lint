"""Check that every composite action step runs one script file. See the README.

There are two interfaces. The command (cli.py) finds a repository's actions and
parses them with yq. A caller that parses with its own tools calls the judge
instead, steps.judge, imported from here as `judge`.
"""

import sys

# Checked here, before any other module of the package is imported, so an older
# interpreter gets this message rather than a syntax error from a newer form.
if sys.version_info < (3, 12):  # noqa: UP036 - the point is to run on older ones
    sys.exit("action-run-lint needs Python 3.12 or newer")

# Below the version check, for the reason it gives.
from action_run_lint.steps import judge

__all__ = ["judge"]

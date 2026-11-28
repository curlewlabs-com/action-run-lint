"""Check that every composite action step runs one script file. See the README.

The command (cli.py) finds a repository's actions and parses them with yq.
Library callers import `judge` here and supply one JSON-compatible document
per file, equivalent to what the command decodes from yq after alias
expansion, with scalar types preserved. Treat parse errors as lint failures
before invoking the judge. See `judge` for the checkout and path requirements.
"""

import sys

# Checked here, before any other module of the package is imported, so an older
# interpreter gets this message rather than a syntax error from a newer form.
if sys.version_info < (3, 12):  # noqa: UP036 - the point is to run on older ones
    sys.exit("action-run-lint needs Python 3.12 or newer")

# Below the version check, for the reason it gives.
from action_run_lint.steps import judge

__all__ = ["judge"]

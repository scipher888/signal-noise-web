import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e120-ssh-git-analogy', 'artifact': 'episode', 'type': 'comparison', 'story': 'Closed AI harnesses commentary', 'quote': 'much as auditable open protocols like SSH and Git displaced proprietary tooling'}


def check(ctx):
    return ctx.need(None, None, 'No source establishes the historical displacement or the analogy.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

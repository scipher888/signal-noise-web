import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e121-ssh-git-history', 'artifact': 'episode', 'type': 'attribution', 'story': 'Closed AI harnesses commentary', 'quote': 'auditable open protocols like SSH and Git displaced proprietary tooling'}


def check(ctx):
    return ctx.need(None, None, 'Need historical sources on adoption, displacement, and the protocol characterization.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

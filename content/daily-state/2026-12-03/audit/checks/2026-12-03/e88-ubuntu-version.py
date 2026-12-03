import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e88-ubuntu-version', 'artifact': 'episode', 'type': 'number', 'story': 'Runtime compatibility', 'quote': 'Ubuntu 24.04'}


def check(ctx):
    return ctx.require('pqc2', r'Ubuntu 24\.04 ships 3\.0\.13')


if __name__ == '__main__':
    run_cli(CLAIM, check)

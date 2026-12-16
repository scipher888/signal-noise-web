import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-ads', 'artifact': 'episode', 'type': 'number', 'story': 'Moscow recruitment', 'quote': 'the group ran Meta ads in at least nine countries'}


def check(ctx):
    return ctx.require('russia', r'Paid Meta ads served in at least nine countries')


if __name__ == '__main__':
    run_cli(CLAIM, check)

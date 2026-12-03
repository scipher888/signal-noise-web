import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e86-node-24-vercel', 'artifact': 'episode', 'type': 'number', 'story': 'Runtime compatibility', 'quote': 'Node 24'}


def check(ctx):
    return ctx.require('pqc2', r'Bumped Vercel to Node 24\.x')


if __name__ == '__main__':
    run_cli(CLAIM, check)

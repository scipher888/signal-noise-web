import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e44-baseline-server-stops', 'artifact': 'episode', 'type': 'number', 'story': 'Hono release', 'quote': "in twenty-four of forty-four runs killed other projects' servers on the same machine"}


def check(ctx):
    return ctx.require('hono', r'Without Hono CLI, 24 of 44 runs stopped the dev servers of other projects on the machine')


if __name__ == '__main__':
    run_cli(CLAIM, check)

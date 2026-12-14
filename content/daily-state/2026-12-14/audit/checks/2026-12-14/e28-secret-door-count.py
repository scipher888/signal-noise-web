import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-secret-door-count', 'artifact': 'episode', 'type': 'number', 'story': 'Tracebit game traps', 'quote': 'Claude Opus 5 checking a secret door over twelve thousand times'}


def check(ctx):
    return ctx.require('nethack', r'Claude Opus 5.*secret door.*(?:over|more than) 12,?000 times')


if __name__ == '__main__':
    run_cli(CLAIM, check)

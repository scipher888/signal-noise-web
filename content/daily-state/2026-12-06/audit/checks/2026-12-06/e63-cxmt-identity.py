import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e63-cxmt-identity', 'artifact': 'episode', 'type': 'attribution', 'story': 'Chip export controls', 'quote': 'Chinese chipmaker CXMT'}


def check(ctx):
    return ctx.require('ramez', r'Chinese (?:chipmaker|memory maker) CXMT', note='The supplied post does not mention CXMT.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e29-unsolved-problems', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Federal statement', 'quote': 'complex previously unsolved math problems'}


def check(ctx):
    return ctx.require('pqc', r'some of the most complex and previously unsolved problems in the field of mathematics')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e87-parsed-baseline', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Weight-space programming', 'quote': 'On already-parsed answers'}


def check(ctx):
    return ctx.require('weight', r'on questions with a parsed base answer')


if __name__ == '__main__':
    run_cli(CLAIM, check)

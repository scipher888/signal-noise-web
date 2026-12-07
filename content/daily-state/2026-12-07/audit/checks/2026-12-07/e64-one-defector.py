import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e64-one-defector', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Frontier AI regulation', 'quote': 'if one lab defects'}


def check(ctx):
    return ctx.require('anthropic', r'all it takes is the defection of one company to put the public at risk')


if __name__ == '__main__':
    run_cli(CLAIM, check)

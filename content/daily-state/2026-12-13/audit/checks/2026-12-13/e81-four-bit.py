import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e81-four-bit', 'artifact': 'episode', 'type': 'number', 'story': 'Offline Ergo', 'quote': 'four-bit weights'}


def check(ctx):
    return ctx.require('open', r'four-bit \(MXFP4\) expert weights', note='Applies to expert weights.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

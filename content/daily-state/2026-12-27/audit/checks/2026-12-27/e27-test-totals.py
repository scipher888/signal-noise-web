import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e27-test-totals', 'artifact': 'episode', 'type': 'number', 'story': 'Nvidia strategy', 'quote': 'it passed twenty JavaScript and eighteen Swift tests'}


def check(ctx):
    return ctx.require('nvidia2', r'Nano passed all 20 JavaScript tests and all 18 Swift tests')


if __name__ == '__main__':
    run_cli(CLAIM, check)

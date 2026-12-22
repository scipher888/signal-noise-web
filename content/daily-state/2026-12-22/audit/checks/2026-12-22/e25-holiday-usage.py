import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e25-holiday-usage', 'artifact': 'episode', 'type': 'number', 'story': 'Claude release', 'quote': 'offering up to double holiday paid usage through January third'}


def check(ctx):
    return ctx.require('anthropic', r'increasing usage limits up to 2x for customers on eligible paid plans from December 21 to January 3', note='Applies only to eligible paid plans; January 3 cutoff is 4 p.m. PT.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

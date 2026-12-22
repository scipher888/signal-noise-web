import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e31-sonnet-gdpx', 'artifact': 'episode', 'type': 'number', 'story': 'Claude release', 'quote': 'Sonnet five point six at twenty-two point one percent'}


def check(ctx):
    return ctx.require('semianalysis_', r'Claude Sonnet 5\.6 scores 22\.1%')


if __name__ == '__main__':
    run_cli(CLAIM, check)

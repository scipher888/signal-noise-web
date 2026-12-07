import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e16-cost-meter', 'artifact': 'episode', 'type': 'number', 'story': 'Freehand', 'quote': 'one-line cost meter'}


def check(ctx):
    return ctx.require('freehand', r'one-line status footer reporting.*cumulative tokens and cost')


if __name__ == '__main__':
    run_cli(CLAIM, check)

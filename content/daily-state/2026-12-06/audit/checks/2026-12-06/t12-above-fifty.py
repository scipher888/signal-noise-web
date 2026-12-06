import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't12-above-fifty', 'artifact': 'takeaways', 'type': 'number', 'story': 'AI takeoff and treaties', 'quote': 'above 50 percent'}


def check(ctx):
    return ctx.require('framing', r'Kokotajlo.*(?:above|over|more than)\s+50\s*(?:%|percent).*rapid takeoff', note='No strict probability lower bound is supplied.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

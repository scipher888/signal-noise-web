import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e49-kokotajlo-odds', 'artifact': 'episode', 'type': 'number', 'story': 'AI timelines', 'quote': 'odds above fifty percent'}


def check(ctx):
    return ctx.require('framing', r'Kokotajlo.*(?:above|over|more than)\s+50\s*(?:%|percent).*rapid takeoff', note='The framing gives no probability for Kokotajlo’s forecast.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

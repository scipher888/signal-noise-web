import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e50-kokotajlo-deadline', 'artifact': 'episode', 'type': 'number', 'story': 'AI timelines', 'quote': 'before 2029'}


def check(ctx):
    return ctx.require('framing', r'Kokotajlo.*rapid takeoff.*before 2029\b', note='The framing gives no strict deadline for this event.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

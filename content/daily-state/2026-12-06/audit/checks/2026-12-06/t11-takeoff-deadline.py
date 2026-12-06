import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't11-takeoff-deadline', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'AI takeoff and treaties', 'quote': 'rapid takeoff before 2029'}


def check(ctx):
    return ctx.require('framing', r'rapid takeoff.*before 2029\b', note='The scan supplies neither this event definition nor its deadline.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

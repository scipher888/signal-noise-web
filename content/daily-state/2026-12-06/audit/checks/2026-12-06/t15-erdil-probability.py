import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't15-erdil-probability', 'artifact': 'takeaways', 'type': 'number', 'story': 'AI takeoff and treaties', 'quote': '10 to 20 percent'}


def check(ctx):
    return ctx.require('framing', r'Erdil.*(?:rapid takeoff|software singularity).*(?<!\d)10\s*%?\s*(?:to|[-–])\s*20\s*(?:%|percent)', note='The scan does not give the probability range.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

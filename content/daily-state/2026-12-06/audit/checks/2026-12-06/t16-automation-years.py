import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't16-automation-years', 'artifact': 'takeaways', 'type': 'number', 'story': 'AI takeoff and treaties', 'quote': '15 to 20 years to full automation'}


def check(ctx):
    return ctx.require('framing', r'Erdil.*(?:(?<!\d)15\s*(?:to|[-–])\s*20 years.*full automation|full automation.*(?<!\d)15\s*(?:to|[-–])\s*20 years)', note='The scan does not give the automation timeline.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

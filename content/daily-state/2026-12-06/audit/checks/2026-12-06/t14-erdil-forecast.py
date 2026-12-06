import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't14-erdil-forecast', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'AI takeoff and treaties', 'quote': 'Ege Erdil put it at 10 to 20 percent with 15 to 20 years to full automation'}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Dwarkesh Podcast.*forecasts and strategic claims remain unverified opinions'), 'Verify the estimates, who gave them, and whether “it” refers to the same event and deadline.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

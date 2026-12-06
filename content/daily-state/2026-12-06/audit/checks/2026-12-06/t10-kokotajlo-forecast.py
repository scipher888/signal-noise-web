import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't10-kokotajlo-forecast', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'AI takeoff and treaties', 'quote': 'Daniel Kokotajlo put rapid takeoff before 2029 above 50 percent'}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Dwarkesh Podcast.*two researchers debating AI timelines'), 'The framing does not identify Kokotajlo or supply the threshold and deadline.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't17-forecast-comparison', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'AI takeoff and treaties', 'quote': "Daniel Kokotajlo put rapid takeoff before 2029 above 50 percent while DeepMind's Ege Erdil put it at 10 to 20 percent"}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Dwarkesh Podcast.*two researchers debating AI timelines'), 'Verify both estimates and whether the speakers used the same event definition and deadline before comparing them.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

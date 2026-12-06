import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't18-treaty-agreement', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'AI takeoff and treaties', 'quote': 'both agreed that treating AI as a zero-sum weapon against China undermines future safety treaties'}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'Dwarkesh Podcast.*US-China coordination'), 'A debate about coordination is not evidence that both speakers agreed on this treaty claim.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

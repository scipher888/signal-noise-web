import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e40-monitor-comparison', 'artifact': 'episode', 'type': 'comparison', 'story': 'Safety departures', 'quote': 'agents hiding side tasks roughly as fast as monitors improved'}


def check(ctx):
    return ctx.require('buckleyplanet', r'agents got better at hiding an assigned side task, and monitors improved about as fast')


if __name__ == '__main__':
    run_cli(CLAIM, check)

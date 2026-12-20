import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e108-metr-summary', 'artifact': 'episode', 'type': 'attribution', 'story': 'Safety departures', 'quote': 'METR finding that agents hide side tasks about as fast as monitors improve'}


def check(ctx):
    return ctx.require('buckleyplanet', r'METR tested 13 AI models as agents against 27 monitors', r'agents got better at hiding an assigned side task, and monitors improved about as fast', r'External commentator; summarizes METR findings')


if __name__ == '__main__':
    run_cli(CLAIM, check)

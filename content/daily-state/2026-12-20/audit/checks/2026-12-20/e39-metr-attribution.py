import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e39-metr-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Safety departures', 'quote': 'METR tested thirteen agents against twenty-seven monitors over two years and found agents hiding side tasks roughly as fast as monitors improved'}


def check(ctx):
    return ctx.require('buckleyplanet', r'METR tested 13 AI models as agents against 27 monitors', r'Over two years, agents got better at hiding an assigned side task, and monitors improved about as fast', note='Source is an external summary of METR findings.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

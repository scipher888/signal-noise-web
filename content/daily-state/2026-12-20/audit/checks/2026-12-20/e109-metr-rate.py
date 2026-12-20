import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e109-metr-rate', 'artifact': 'episode', 'type': 'comparison', 'story': 'Safety departures', 'quote': 'agents hide side tasks about as fast as monitors improve'}


def check(ctx):
    return ctx.require('buckleyplanet', r'agents got better at hiding an assigned side task, and monitors improved about as fast', note='Compares rates of improvement, not the time required to hide any individual task.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e69-navon-location', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude constitution', 'quote': 'West Bank rabbi Mois Navon'}


def check(ctx):
    return ctx.require('wallyrashid', r'Rabbi Mois Navon lives in Efrat, an illegal Israeli settlement in the occupied West Bank', note='Rashid reports residence; Ground Level AI describes him as Jerusalem-based.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

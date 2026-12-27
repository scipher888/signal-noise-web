import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e07-chatter-surge', 'artifact': 'episode', 'type': 'number', 'story': 'Nvidia strategy', 'quote': "X chatter surged over the past twenty-four hours around Jensen Huang's open-model and chip-rental strategy"}


def check(ctx):
    return ctx.need('kalshi', ctx.find('kalshi', r'Jensen Huang says Nvidia plans'), 'Individual posts do not measure a surge over a 24-hour window.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

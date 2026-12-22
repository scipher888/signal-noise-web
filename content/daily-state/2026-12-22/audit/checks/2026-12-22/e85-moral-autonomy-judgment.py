import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e85-moral-autonomy-judgment', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude Constitution', 'quote': 'critics warning against AI moral autonomy have the firmer footing'}


def check(ctx):
    return ctx.need('anthropic22222', ctx.find('anthropic22222', r'Claude models are the only ones that move in this direction'), 'Judgment about competing views on authority and model welfare.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

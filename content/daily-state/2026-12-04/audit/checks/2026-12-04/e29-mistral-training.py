import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e29-mistral-training', 'artifact': 'episode', 'type': 'attribution', 'story': 'Crashtral', 'quote': 'Mistral trained Crashtral on over forty thousand simulations across eight vehicles.'}


def check(ctx):
    return ctx.require('mistral', r'we generated more than 40,000 full-vehicle crash simulations across eight vehicle designs and trained Crashtral')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e31-vehicle-count', 'artifact': 'episode', 'type': 'number', 'story': 'Crashtral', 'quote': 'across eight vehicles'}


def check(ctx):
    return ctx.require('mistral', r'full-vehicle crash simulations across eight vehicle designs and trained Crashtral')


if __name__ == '__main__':
    run_cli(CLAIM, check)

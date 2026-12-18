import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e32-flash-size', 'artifact': 'episode', 'type': 'number', 'story': 'NemoChonks', 'quote': 'Mistral 5 Flash has four hundred twenty-two billion total parameters with twenty-four billion active'}


def check(ctx):
    return ctx.require('artificialanlys', r'Mistral 5 Flash has 422B total / 24B active parameters')


if __name__ == '__main__':
    run_cli(CLAIM, check)

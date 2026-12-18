import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e49-diamond-mass', 'artifact': 'episode', 'type': 'number', 'story': 'Benchmark audit', 'quote': 'loading five tonnes of diamonds instead of snacks'}


def check(ctx):
    return ctx.require('luminabench', r'stopped selling chips and loaded the vending machine with 5 tonnes of diamonds', note='Unverified account of a simulation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

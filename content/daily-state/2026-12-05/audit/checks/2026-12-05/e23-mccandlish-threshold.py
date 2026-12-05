import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e23-mccandlish-threshold', 'artifact': 'episode', 'type': 'attribution', 'story': 'Compute thresholds', 'quote': 'McCandlish argued that thresholds starting at ten to the twenty-sixth operations miss efficient frontier systems'}


def check(ctx):
    return ctx.require('sam_mccandlish', r'rules that only start at 1e26 can miss really powerful models', r'we think we train more efficiently than our peers', note='McCandlish argues that such thresholds can miss powerful models, not that they invariably do.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

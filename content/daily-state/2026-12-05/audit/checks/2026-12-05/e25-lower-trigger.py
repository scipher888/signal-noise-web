import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e25-lower-trigger', 'artifact': 'episode', 'type': 'number', 'story': 'Compute thresholds', 'quote': 'backing a trigger at ten to the twenty-fifth for major developers'}


def check(ctx):
    return ctx.require('sam_mccandlish', r'we[’\x27]ve proposed covering large developers[’\x27] models from 1e25\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)

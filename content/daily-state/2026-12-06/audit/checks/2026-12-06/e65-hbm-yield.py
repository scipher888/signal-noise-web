import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e65-hbm-yield', 'artifact': 'episode', 'type': 'number', 'story': 'Chip export controls', 'quote': 'at forty percent yield'}


def check(ctx):
    return ctx.require('ramez', r'CXMT.*HBM3e.*(?<![\d.])40\s*(?:%|percent)\s+yield', note='The supplied post gives no CXMT HBM3e yield.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

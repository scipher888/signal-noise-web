import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e64-hbm-production', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Chip export controls', 'quote': 'CXMT began mass producing HBM3e memory in November'}


def check(ctx):
    return ctx.require('ramez', r'CXMT.*(?:began|started).*mass produc.*HBM3e.*November', note='Verify the production stage, product generation, and month in the missing cited report.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

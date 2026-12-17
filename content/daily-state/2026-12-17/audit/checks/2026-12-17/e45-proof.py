import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e45-proof', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Four-state lawsuit', 'quote': 'without proof of safety'}


def check(ctx):
    return ctx.require('four2', r'unless the company can show that replacing humans in that work would pose no risk')


if __name__ == '__main__':
    run_cli(CLAIM, check)

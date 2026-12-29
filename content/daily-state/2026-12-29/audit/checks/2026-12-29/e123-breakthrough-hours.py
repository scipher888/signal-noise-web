import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e123-breakthrough-hours', 'artifact': 'episode', 'type': 'number', 'story': 'Nvidia rumor', 'quote': 'seventy-two-hour breakthroughs'}


def check(ctx):
    return ctx.require('kcapitalx', r'Solved months of GPU engineering work in just 72 hours', r'These claims remain unverified', note='Checks the rumored time figure, not that any breakthrough occurred.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e65-rumored-hours', 'artifact': 'episode', 'type': 'number', 'story': 'Nvidia rumor', 'quote': 'seventy-two hours'}


def check(ctx):
    return ctx.require('kcapitalx', r'Solved months of GPU engineering work in just 72 hours', r'These claims remain unverified')


if __name__ == '__main__':
    run_cli(CLAIM, check)

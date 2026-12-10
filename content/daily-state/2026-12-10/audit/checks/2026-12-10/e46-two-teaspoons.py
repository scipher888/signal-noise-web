import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e46-two-teaspoons', 'artifact': 'episode', 'type': 'comparison', 'story': 'Heavy workloads', 'quote': 'more than two teaspoons per query'}


def check(ctx):
    return ctx.require('openai', r'Average: 11 milliliters, a little over two teaspoons')


if __name__ == '__main__':
    run_cli(CLAIM, check)

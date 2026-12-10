import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e45-indirect-average', 'artifact': 'episode', 'type': 'number', 'story': 'Heavy workloads', 'quote': 'On indirect power-plant water, the average hits eleven milliliters'}


def check(ctx):
    return ctx.require('openai', r'Water consumed to generate electricity \(U\.S\. sites only\)', r'Average: 11 milliliters, a little over two teaspoons')


if __name__ == '__main__':
    run_cli(CLAIM, check)

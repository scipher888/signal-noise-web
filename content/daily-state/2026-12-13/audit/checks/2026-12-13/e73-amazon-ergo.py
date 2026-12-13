import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e73-amazon-ergo', 'artifact': 'episode', 'type': 'attribution', 'story': 'Offline Ergo', 'quote': "Amazon's Ergo model"}


def check(ctx):
    return ctx.require('open', r'Amazon.s 1\.1-trillion-parameter Ergo model')


if __name__ == '__main__':
    run_cli(CLAIM, check)

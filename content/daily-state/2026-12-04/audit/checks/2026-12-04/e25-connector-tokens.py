import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e25-connector-tokens', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Crashtral', 'quote': 'assigns dedicated tokens to welds, joints, and connectors'}


def check(ctx):
    return ctx.require('mistral', r'specialized tokens for welds, joints and other connectors')


if __name__ == '__main__':
    run_cli(CLAIM, check)

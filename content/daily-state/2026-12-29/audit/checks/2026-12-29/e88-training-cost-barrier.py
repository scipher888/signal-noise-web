import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e88-training-cost-barrier', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Open versus closed', 'quote': 'training costs deter misuse'}


def check(ctx):
    return ctx.require('snowden', r'Training a powerful model from scratch costs hundreds of millions of dollars or more, and he sees that cost as the main barrier', note='Supports Hinton’s argument about access to powerful models, not measured deterrence.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

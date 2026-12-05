import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e56-block-size', 'artifact': 'episode', 'type': 'number', 'story': 'FLUNG 8B', 'quote': 'blocks of one hundred twenty-eight tokens'}


def check(ctx):
    return ctx.require('bfl', r'FLUNG denoises blocks of 128 tokens')


if __name__ == '__main__':
    run_cli(CLAIM, check)

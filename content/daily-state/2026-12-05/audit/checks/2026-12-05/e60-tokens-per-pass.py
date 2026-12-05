import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e60-tokens-per-pass', 'artifact': 'episode', 'type': 'number', 'story': 'FLUNG 8B', 'quote': 'emitting up to six point five tokens per forward pass with early stopping'}


def check(ctx):
    return ctx.require('bfl', r'up to 6\.5 tok/fwd at 32 steps with early stopping')


if __name__ == '__main__':
    run_cli(CLAIM, check)

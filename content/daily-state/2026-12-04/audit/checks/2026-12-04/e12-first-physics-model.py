import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-first-physics-model', 'artifact': 'episode', 'type': 'number', 'story': 'Crashtral', 'quote': 'its first physics foundation model'}


def check(ctx):
    return ctx.require('mistral', r'Crashtral, our first physics foundation model')


if __name__ == '__main__':
    run_cli(CLAIM, check)

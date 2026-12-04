import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e32-comparison-model-size', 'artifact': 'episode', 'type': 'number', 'story': 'Crashtral', 'quote': 'At one point five billion parameters'}


def check(ctx):
    return ctx.require('mistral', r'At 1\.5 billion parameters, a single Crashtral model')


if __name__ == '__main__':
    run_cli(CLAIM, check)

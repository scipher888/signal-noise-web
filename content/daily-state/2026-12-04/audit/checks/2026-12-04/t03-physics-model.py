import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't03-physics-model', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Crashtral', 'quote': 'physics model'}


def check(ctx):
    return ctx.require('mistral', r'Mistral Crash Dynamics, aka Crashtral, is a physics foundation model')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e74-training-stack', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Grok claims', 'quote': 'via custom C and C++ and Starlink networking'}


def check(ctx):
    return ctx.require('spacex', r'using what Musk calls a first-principles C/C\+\+ stack and Starlink networking software')


if __name__ == '__main__':
    run_cli(CLAIM, check)

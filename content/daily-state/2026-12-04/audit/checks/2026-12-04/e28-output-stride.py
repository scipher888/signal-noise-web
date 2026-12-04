import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-output-stride', 'artifact': 'episode', 'type': 'number', 'story': 'Crashtral', 'quote': 'every five milliseconds'}


def check(ctx):
    return ctx.require('mistral', r'Node displacement, plus von Mises stress and plastic strain.*at a 5 ms stride')


if __name__ == '__main__':
    run_cli(CLAIM, check)

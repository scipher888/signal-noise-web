import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't14-seven-billion-model-size', 'artifact': 'takeaways', 'type': 'number', 'story': 'PocketRL', 'quote': '7-billion-parameter'}


def check(ctx):
    return ctx.require('pocketrl', r'RLVR code base that trains a 7B model on a single RTX 5090')


if __name__ == '__main__':
    run_cli(CLAIM, check)

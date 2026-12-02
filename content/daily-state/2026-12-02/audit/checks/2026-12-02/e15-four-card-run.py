import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e15-four-card-run', 'artifact': 'episode', 'type': 'number', 'story': 'PocketRL', 'quote': 'training a twenty-seven-billion-parameter model on four cards without CPU offloading'}


def check(ctx):
    return ctx.require('pocketrl', r'a single RTX 5090 and a 27B model on only four, without CPU offloading')


if __name__ == '__main__':
    run_cli(CLAIM, check)

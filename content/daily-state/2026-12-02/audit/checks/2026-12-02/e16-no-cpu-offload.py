import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e16-no-cpu-offload', 'artifact': 'episode', 'type': 'qualifier', 'story': 'PocketRL', 'quote': 'without CPU offloading'}


def check(ctx):
    return ctx.require('pocketrl', r'a 27B model on only four, without CPU offloading')


if __name__ == '__main__':
    run_cli(CLAIM, check)

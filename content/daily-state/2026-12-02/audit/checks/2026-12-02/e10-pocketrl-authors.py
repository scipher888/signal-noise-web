import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e10-pocketrl-authors', 'artifact': 'episode', 'type': 'attribution', 'story': 'PocketRL', 'quote': 'open-sourced by researchers Stephen Chung and Wenyu Du'}


def check(ctx):
    return ctx.require('pocketrl', r'Authors:\s*Stephen Chung,\s*Wenyu Du\b', r'We open-source our PocketRL code base')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't17-under-eight-hours', 'artifact': 'takeaways', 'type': 'number', 'story': 'PocketRL', 'quote': 'under eight hours'}


def check(ctx):
    return ctx.require('pocketrl', r'train a competitive 7B model in less than 8 hours')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e08-wu-date', 'artifact': 'episode', 'type': 'number', 'story': 'Claude protein data', 'quote': 'December twenty-fifth'}


def check(ctx):
    return ctx.require('opus', r'Fang Wu \(@WUFang40615703\) December 25, 2026')


if __name__ == '__main__':
    run_cli(CLAIM, check)

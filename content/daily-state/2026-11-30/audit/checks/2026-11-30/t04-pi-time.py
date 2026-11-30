import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't04-pi-time', 'artifact': 'takeaways', 'type': 'number', 'story': 'Bottega', 'quote': '1,116 minutes'}


def check(ctx):
    return ctx.require('bottega', r'243 minutes against 1,116\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)

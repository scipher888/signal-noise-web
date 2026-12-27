import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e46-epoch-date', 'artifact': 'episode', 'type': 'number', 'story': 'Open versus closed AI', 'quote': 'December twenty-second'}


def check(ctx):
    return ctx.require('open', r'Dec\. 22, 2026')


if __name__ == '__main__':
    run_cli(CLAIM, check)

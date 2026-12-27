import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't02-epoch-date', 'artifact': 'takeaways', 'type': 'number', 'story': 'Open-model frontier gap', 'quote': 'December 22'}


def check(ctx):
    return ctx.require('open', r'Dec\. 22, 2026')


if __name__ == '__main__':
    run_cli(CLAIM, check)

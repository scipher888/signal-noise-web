import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't02-week', 'artifact': 'takeaways', 'type': 'number', 'story': 'Bottega', 'quote': '89-task week'}


def check(ctx):
    return ctx.require('bottega', r'one week \(89 tasks\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't08-approximate-rate', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Monitor study', 'quote': 'nearly 23 percent'}


def check(ctx):
    return ctx.require('fadyeid', r'log-editing attacks pushed that to about 23%')


if __name__ == '__main__':
    run_cli(CLAIM, check)

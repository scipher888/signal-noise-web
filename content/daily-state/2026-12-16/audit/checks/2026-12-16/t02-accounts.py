import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't02-accounts', 'artifact': 'takeaways', 'type': 'number', 'story': 'Moscow recruitment network', 'quote': 'used at least twelve Claude accounts'}


def check(ctx):
    return ctx.require('russia', r'one of at least 12 accounts being used in a larger operation to recruit foreign nationals')


if __name__ == '__main__':
    run_cli(CLAIM, check)

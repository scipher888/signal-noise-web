import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-claude-accounts', 'artifact': 'episode', 'type': 'number', 'story': 'Moscow recruitment', 'quote': 'Using at least twelve Claude accounts'}


def check(ctx):
    return ctx.require('russia', r'one of at least 12 accounts being used in a larger operation to recruit foreign nationals')


if __name__ == '__main__':
    run_cli(CLAIM, check)

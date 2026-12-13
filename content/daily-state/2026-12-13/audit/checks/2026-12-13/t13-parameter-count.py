import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't13-parameter-count', 'artifact': 'takeaways', 'type': 'number', 'story': 'Offline Ergo demo', 'quote': '1.1-trillion-parameter Ergo model'}


def check(ctx):
    return ctx.require('open', r'1\.1-trillion-parameter Ergo model')


if __name__ == '__main__':
    run_cli(CLAIM, check)

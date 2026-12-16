import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't03-account-minimum', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Moscow recruitment network', 'quote': 'at least twelve'}


def check(ctx):
    return ctx.require('russia', r'one of at least 12 accounts being used in a larger operation')


if __name__ == '__main__':
    run_cli(CLAIM, check)

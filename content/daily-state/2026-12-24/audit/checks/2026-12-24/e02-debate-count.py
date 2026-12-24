import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e02-debate-count', 'artifact': 'episode', 'type': 'number', 'story': 'Daily State of AI', 'quote': "Today's feeds center on four debates"}


def check(ctx):
    return ctx.require('framing', r'today.s feeds center on (?:four|4) debates')


if __name__ == '__main__':
    run_cli(CLAIM, check)

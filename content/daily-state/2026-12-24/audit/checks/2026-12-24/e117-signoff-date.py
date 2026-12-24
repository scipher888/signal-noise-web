import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e117-signoff-date', 'artifact': 'episode', 'type': 'number', 'story': 'Daily State of AI', 'quote': 'Thursday, December 24th'}


def check(ctx):
    return ctx.require('framing', r'Thursday, December 24(?:th)?\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)

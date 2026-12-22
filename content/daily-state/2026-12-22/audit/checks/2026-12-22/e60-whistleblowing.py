import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e60-whistleblowing', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude Constitution', 'quote': 'barring unauthorized whistleblowing'}


def check(ctx):
    return ctx.require('anthropic2222', r'Explicitly directing Claude not to engage in unauthorized whistleblowing')


if __name__ == '__main__':
    run_cli(CLAIM, check)

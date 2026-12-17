import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-unproved', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Four-state lawsuit', 'quote': 'complaint allegations remain unproved in court'}


def check(ctx):
    return ctx.require('framing', r'underlying safety and misconduct allegations remain unproven legal claims')


if __name__ == '__main__':
    run_cli(CLAIM, check)

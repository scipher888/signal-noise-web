import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e76-monday-signoff', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Daily State of AI', 'quote': 'the Daily State of AI for Monday'}


def check(ctx):
    return ctx.require('framing', r'Daily State of AI for Monday|Monday,? December 7(?:th)?,? 2026')


if __name__ == '__main__':
    run_cli(CLAIM, check)

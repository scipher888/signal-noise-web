import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e01-date', 'artifact': 'episode', 'type': 'number', 'story': 'Daily briefing', 'quote': 'Sunday, December 20th, 2026'}


def check(ctx):
    return ctx.require('framing', r'(?:Sunday, December 20(?:th)?, 2026|2026-12-20)')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e03-edition-date', 'artifact': 'episode', 'type': 'number', 'story': 'Daily State of AI', 'quote': 'the Daily State of AI for Saturday, December 5th, 2026'}


def check(ctx):
    return ctx.require('framing', r'Daily State of AI for Saturday, December 5(?:th)?, 2026')


if __name__ == '__main__':
    run_cli(CLAIM, check)

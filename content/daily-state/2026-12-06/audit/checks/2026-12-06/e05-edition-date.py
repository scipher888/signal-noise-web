import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-edition-date', 'artifact': 'episode', 'type': 'number', 'story': 'Edition', 'quote': 'Daily State of AI for Sunday, December 6th, 2026'}


def check(ctx):
    return ctx.require('framing', r'Daily State of AI for Sunday, December 6(?:th)?, 2026', note='The supplied scan text does not explicitly identify the edition date and weekday.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

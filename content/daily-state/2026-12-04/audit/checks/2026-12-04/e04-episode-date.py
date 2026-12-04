import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e04-episode-date', 'artifact': 'episode', 'type': 'number', 'story': 'Opening', 'quote': 'Friday, December 4th, 2026'}


def check(ctx):
    return ctx.require('framing', r'Friday, December 4(?:th)?, 2026', note='The scan must establish the episode date and weekday, not the date of a story.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

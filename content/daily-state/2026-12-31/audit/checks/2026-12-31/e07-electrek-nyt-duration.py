import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e07-electrek-nyt-duration', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok distillation', 'quote': "a New York Times investigation covered by Electrek reports SpaceX engineers spent over a year using Anthropic's Claude to train Grok"}


def check(ctx):
    return ctx.require('spacex', r'Fred Lambert \| Dec 30 2026', r'The Times reports, citing current and former employees, that SpaceX used Anthropic’s models to improve Grok for more than a year', r'Tesla lost access to Claude after SpaceX used it to train Grok: report')


if __name__ == '__main__':
    run_cli(CLAIM, check)

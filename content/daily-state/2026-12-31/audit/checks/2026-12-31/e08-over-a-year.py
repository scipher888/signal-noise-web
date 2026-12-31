import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e08-over-a-year', 'artifact': 'episode', 'type': 'number', 'story': 'Grok distillation', 'quote': "spent over a year using Anthropic's Claude to train Grok"}


def check(ctx):
    return ctx.require('spacex', r'The Times reports, citing current and former employees, that SpaceX used Anthropic’s models to improve Grok for more than a year', r'Tesla lost access to Claude after SpaceX used it to train Grok: report')


if __name__ == '__main__':
    run_cli(CLAIM, check)

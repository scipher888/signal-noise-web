import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e22-monday-release', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude release', 'quote': 'Anthropic shipped Claude Opus five point six and Sonnet five point six on Monday'}


def check(ctx):
    return ctx.require('anthropic22', r'On Monday, Anthropic introduced two new models.{0,10}Claude Opus 5\.6 and Claude Sonnet 5\.6')


if __name__ == '__main__':
    run_cli(CLAIM, check)

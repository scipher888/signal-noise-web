import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e83-safer-ai-regions', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic public survey', 'quote': 'North America, Europe, and East Asia asked first for safer AI'}


def check(ctx):
    return ctx.require('anthropic2', r'Safer AI was the top request in North America, Europe, and East Asia')


if __name__ == '__main__':
    run_cli(CLAIM, check)

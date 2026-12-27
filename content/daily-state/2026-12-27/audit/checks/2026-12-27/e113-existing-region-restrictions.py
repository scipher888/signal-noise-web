import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e113-existing-region-restrictions', 'artifact': 'episode', 'type': 'qualifier', 'story': 'No Claude license', 'quote': 'layered atop existing regional blocks'}


def check(ctx):
    return ctx.require('coinbureau', r'the company that banned China from Claude first', r'Anthropic already blocks users in mainland China, Hong Kong and Macau from Claude')


if __name__ == '__main__':
    run_cli(CLAIM, check)

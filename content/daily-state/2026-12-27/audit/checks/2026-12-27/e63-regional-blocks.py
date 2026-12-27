import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e63-regional-blocks', 'artifact': 'episode', 'type': 'attribution', 'story': 'No Claude license', 'quote': 'Anthropic already blocks mainland China, Hong Kong, and Macau'}


def check(ctx):
    return ctx.require('coinbureau', r'Anthropic already blocks users in mainland China, Hong Kong and Macau from Claude')


if __name__ == '__main__':
    run_cli(CLAIM, check)

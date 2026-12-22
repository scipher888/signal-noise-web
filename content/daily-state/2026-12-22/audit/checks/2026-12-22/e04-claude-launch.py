import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e04-claude-launch', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude release', 'quote': 'Anthropic releasing Claude Opus five point six and Sonnet five point six amid usage restrictions'}


def check(ctx):
    return ctx.require('anthropic', r'launching Opus 5\.6 and Sonnet 5\.6.{0,150}strong safeguards', r'safety mechanisms block certain categories of activity')


if __name__ == '__main__':
    run_cli(CLAIM, check)

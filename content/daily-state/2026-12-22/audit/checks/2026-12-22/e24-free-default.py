import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e24-free-default', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude release', 'quote': 'making Sonnet the Free default on claude.ai'}


def check(ctx):
    return ctx.require('anthropic', r'Sonnet 5\.6 also shows greatly improved intelligence', r'new default model on our Free plan on claude\.ai', r'free users have access to Sonnet 5\.6 by default')


if __name__ == '__main__':
    run_cli(CLAIM, check)

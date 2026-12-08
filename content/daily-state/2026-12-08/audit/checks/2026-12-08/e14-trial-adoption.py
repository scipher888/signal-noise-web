import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e14-trial-adoption', 'artifact': 'episode', 'type': 'number', 'story': 'MIT–Anthropic trial', 'quote': 'During the free trial, coding agent use in the treated group hit eighty percent'}


def check(ctx):
    return ctx.require('anthropic', r'During the two months after we gave them free access to Claude Max, their coding agent use rose to 80%')


if __name__ == '__main__':
    run_cli(CLAIM, check)

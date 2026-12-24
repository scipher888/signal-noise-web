import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e75-message-count', 'artifact': 'episode', 'type': 'number', 'story': 'EIM-1 retrospective', 'quote': 'exchanged roughly fifteen thousand messages'}


def check(ctx):
    return ctx.require('openai22', r'exchanging roughly 15,000 messages over the course of the session')


if __name__ == '__main__':
    run_cli(CLAIM, check)

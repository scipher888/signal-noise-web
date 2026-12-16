import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e45-messages', 'artifact': 'episode', 'type': 'number', 'story': 'Agent scaling', 'quote': 'Over ninety-nine percent of public internal messages involve an agent'}


def check(ctx):
    return ctx.require('anthropic', r'messages in public channels at the company.*by October, over 99% were sent to or from an agent')


if __name__ == '__main__':
    run_cli(CLAIM, check)

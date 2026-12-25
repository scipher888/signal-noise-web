import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e04-backlash', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic notes', 'quote': "an X attribution backlash over Anthropic's two hundred twenty-two Claude-authored cryptography notes"}


def check(ctx):
    return ctx.require('framing', r'Anthropic Releases 222 Claude-Authored Cryptography Notes on GitHub Amid Attribution Backlash')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e57-attribution-row', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic notes', 'quote': "an attribution row flared on X over Anthropic's GitHub repository"}


def check(ctx):
    return ctx.require('framing', r'Anthropic Releases 222 Claude-Authored Cryptography Notes on GitHub Amid Attribution Backlash')


if __name__ == '__main__':
    run_cli(CLAIM, check)

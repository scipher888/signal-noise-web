import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e58-repo-release', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic notes', 'quote': "Anthropic's GitHub repository of two hundred twenty-two cryptography and complexity notes posted Tuesday"}


def check(ctx):
    return ctx.require('anthropic', r'Anthropic published a GitHub repository, anthropics/crypto-notes, containing 222 research notes on cryptography and complexity theory', r'The repo went live Tuesday')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e150-anthropic-count', 'artifact': 'episode', 'type': 'number', 'story': 'Anthropic notes', 'quote': "Anthropic's two hundred twenty-two cryptography notes"}


def check(ctx):
    return ctx.require('anthropic', r'Anthropic published a GitHub repository, anthropics/crypto-notes, containing 222 research notes on cryptography and complexity theory')


if __name__ == '__main__':
    run_cli(CLAIM, check)

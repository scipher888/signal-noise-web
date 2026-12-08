import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-access-value', 'artifact': 'episode', 'type': 'number', 'story': 'MIT–Anthropic trial', 'quote': 'worth two hundred dollars'}


def check(ctx):
    return ctx.require('anthropic', r'subscription fee \(\$200 for the two months\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)

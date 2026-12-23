import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-token-equivalent', 'artifact': 'episode', 'type': 'number', 'story': 'METR Anthropic audit', 'quote': 'roughly one hundred million dollars in API-equivalent tokens'}


def check(ctx):
    return ctx.require('metr', r'used tokens on the order of \$100M at public API prices')


if __name__ == '__main__':
    run_cli(CLAIM, check)

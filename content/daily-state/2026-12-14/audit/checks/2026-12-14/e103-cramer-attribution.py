import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e103-cramer-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Astra usage limits', 'quote': "developer David Cramer flagged Astra's repetitive game aesthetic"}


def check(ctx):
    return ctx.require('framing', r'David Cramer.*(?:repetitive|samey).*game')


if __name__ == '__main__':
    run_cli(CLAIM, check)

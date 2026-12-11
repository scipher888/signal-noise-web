import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e02-update-date', 'artifact': 'episode', 'type': 'number', 'story': 'Anthropic risk update', 'quote': 'On December tenth'}


def check(ctx):
    return ctx.require('anthropic', r'Published\s*Dec 10, 2026')


if __name__ == '__main__':
    run_cli(CLAIM, check)

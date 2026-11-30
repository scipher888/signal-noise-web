import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e20-milliseconds', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Bottega', 'quote': 'in milliseconds with no model call'}


def check(ctx):
    return ctx.require('bottega', r'Rebuilding\s+takes milliseconds and no model call')


if __name__ == '__main__':
    run_cli(CLAIM, check)

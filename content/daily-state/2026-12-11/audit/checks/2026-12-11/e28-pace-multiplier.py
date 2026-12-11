import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e28-pace-multiplier', 'artifact': 'episode', 'type': 'number', 'story': 'METR review', 'quote': 'roughly one point nine times the prior pace'}


def check(ctx):
    return ctx.require('metr', r'an estimated 1\.9x the pre-October 2025 rate')


if __name__ == '__main__':
    run_cli(CLAIM, check)

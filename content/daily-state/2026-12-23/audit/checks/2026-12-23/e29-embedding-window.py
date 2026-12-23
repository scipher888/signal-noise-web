import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e29-embedding-window', 'artifact': 'episode', 'type': 'qualifier', 'story': 'METR Anthropic audit', 'quote': 'from late September to December'}


def check(ctx):
    return ctx.require('metr', r'The embedded evaluation project ran from Sep 28, 2026 through Dec 11, 2026')


if __name__ == '__main__':
    run_cli(CLAIM, check)

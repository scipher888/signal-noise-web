import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e79-weights-only', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Commentary', 'quote': 'unresearched, weights-only'}


def check(ctx):
    return ctx.need(None, None, 'The supplied sources do not establish tool use or research settings.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

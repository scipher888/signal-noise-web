import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e111-engineering-progress', 'artifact': 'episode', 'type': 'opinion', 'story': 'Ling-3.3-flash', 'quote': 'genuine engineering progress'}


def check(ctx):
    return ctx.need(None, None, 'Editorial evaluation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

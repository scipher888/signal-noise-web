import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e55-stale', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Selune', 'quote': 'blocking any agent with stale context from committing or purging work'}


def check(ctx):
    return ctx.require('iohk_charles', r'An agent working from stale context cannot flush, commit or purge')


if __name__ == '__main__':
    run_cli(CLAIM, check)

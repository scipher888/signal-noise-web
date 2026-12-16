import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e34-static-failure', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Adaptive exploits', 'quote': 'a hardcoded script failed every run on a busy Rocky Linux machine as traffic shifted memory layouts'}


def check(ctx):
    return ctx.require('dynamic', r'On our Rocky Linux test server under heavy load, the hardcoded exploit stopped in every run we observed', r'the heap state dependent on live traffic and network conditions')


if __name__ == '__main__':
    run_cli(CLAIM, check)

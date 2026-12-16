import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e08-skala', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Moscow recruitment', 'quote': 'Skala Technologies, a Moscow software company'}


def check(ctx):
    return ctx.require('russia', r'Skala Technologies LLC, a software company registered in Moscow')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e80-sort-payload', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Truss', 'quote': "sorting tables without losing any key's payload"}


def check(ctx):
    return ctx.require('btaylor', r'Sort a table by one column and every key keeps its original payload, even when keys repeat')


if __name__ == '__main__':
    run_cli(CLAIM, check)

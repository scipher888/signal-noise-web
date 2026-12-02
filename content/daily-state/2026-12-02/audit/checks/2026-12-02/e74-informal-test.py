import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e74-informal-test', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Ergo', 'quote': 'In informal developer tests'}


def check(ctx):
    return ctx.require('nmatt0', r'Independent developer sharing preliminary informal testing;\s*not a formal benchmark replication')


if __name__ == '__main__':
    run_cli(CLAIM, check)

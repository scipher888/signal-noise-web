import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e78-memory', 'artifact': 'episode', 'type': 'number', 'story': 'Offline Ergo', 'quote': 'sixteen gigabytes of memory'}


def check(ctx):
    return ctx.require('open', r'Acer Aspire Go 15 with 16 GB of memory')


if __name__ == '__main__':
    run_cli(CLAIM, check)

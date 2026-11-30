import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e13-no-compaction', 'artifact': 'episode', 'type': 'attribution', 'story': 'Bottega', 'quote': 'Bottega removes compaction altogether'}


def check(ctx):
    return ctx.require('bottega', r'nothing ever needs compressing; bottega')


if __name__ == '__main__':
    run_cli(CLAIM, check)

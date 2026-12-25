import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e115-open-line-count', 'artifact': 'episode', 'type': 'number', 'story': 'Nvidia pivot', 'quote': 'five open-model lines'}


def check(ctx):
    return ctx.require('nvidia', r'He counted five open-model lines')


if __name__ == '__main__':
    run_cli(CLAIM, check)

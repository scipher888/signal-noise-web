import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e128-unanimous-senate', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Nvidia pivot', 'quote': 'a unanimous Senate'}


def check(ctx):
    return ctx.require('nvidia', r'three chip export-control bills.*after unanimous Senate passage')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e127-three-bills', 'artifact': 'episode', 'type': 'number', 'story': 'Nvidia pivot', 'quote': 'three export-control bills'}


def check(ctx):
    return ctx.require('nvidia', r'Congress sent three chip export-control bills')


if __name__ == '__main__':
    run_cli(CLAIM, check)

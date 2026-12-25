import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e126-congress-passage', 'artifact': 'episode', 'type': 'attribution', 'story': 'Nvidia pivot', 'quote': 'congressional passage of three export-control bills by a unanimous Senate and a three hundred thirty-one to zero House vote'}


def check(ctx):
    return ctx.require('nvidia', r'Congress sent three chip export-control bills to the president.s desk on a 331-0 House vote after unanimous Senate passage, The Verge reported')


if __name__ == '__main__':
    run_cli(CLAIM, check)

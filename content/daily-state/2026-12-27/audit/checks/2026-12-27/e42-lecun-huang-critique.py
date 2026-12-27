import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e42-lecun-huang-critique', 'artifact': 'episode', 'type': 'attribution', 'story': 'Open versus closed AI', 'quote': 'faulted Yann LeCun and Huang for dismissing superintelligence'}


def check(ctx):
    return ctx.require('teortaxestex', r'most proponents of open AI just don.t believe in big-S ASI', r'Look at Yann LeCun, Andrew Ng, George Gotz, Arthur Mensch, Jensen Huang', r'Huang got unironically vicious when ridiculing the "science fiction" aspect')


if __name__ == '__main__':
    run_cli(CLAIM, check)

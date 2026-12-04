import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e24-mesh-grouping', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Crashtral', 'quote': 'It groups neighboring mesh elements into patches and parts'}


def check(ctx):
    return ctx.require('mistral', r'groups a vehicle mesh into patches of neighboring elements and into parts')


if __name__ == '__main__':
    run_cli(CLAIM, check)

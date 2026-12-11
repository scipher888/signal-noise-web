import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e34-compute-check-canceled', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR review', 'quote': 'canceled a planned compute-allocation check'}


def check(ctx):
    return ctx.require('metr', r'Anthropic canceled a compute allocation component of this assessment', r'contracted scope of this project originally included a verification of Anthropic’s compute allocation')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e93-huang-dismissal', 'artifact': 'episode', 'type': 'attribution', 'story': 'Open versus closed', 'quote': "Huang dismissing Hinton's forecasts"}


def check(ctx):
    return ctx.require('snowden', r'Others doubt Hinton.s forecasts altogether', r'In September, Nvidia.s Jensen Huang said that all of his predictions had been wrong')


if __name__ == '__main__':
    run_cli(CLAIM, check)

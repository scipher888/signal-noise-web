import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e07-nvidia-debate', 'artifact': 'episode', 'type': 'attribution', 'story': 'Nvidia pivot', 'quote': "X debate over Nvidia CEO Jensen Huang's open-model and chip-rental pivot"}


def check(ctx):
    q = ctx.find('three_cube', r'This is another brilliant strategic move by Jensen')
    return ctx.need('three_cube', q, 'One favorable post does not establish a debate about both parts of the strategy.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

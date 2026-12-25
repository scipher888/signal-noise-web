import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e109-podcast-debate', 'artifact': 'episode', 'type': 'attribution', 'story': 'Nvidia pivot', 'quote': "X users debated Nvidia CEO Jensen Huang's No Priors podcast declaration"}


def check(ctx):
    return ctx.need('three_cube', ctx.find('three_cube', r'I.m betting on Jensen and his vision'), 'The snapshot shows one reaction, not a debate among users.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e62-huang-title', 'artifact': 'episode', 'type': 'attribution', 'story': 'Nvidia rumor', 'quote': 'Nvidia chief executive Jensen Huang'}


def check(ctx):
    return ctx.require('kcapitalx', r'(?:NVIDIA.{0,10}(?:CEO|chief executive).{0,10}Jensen Huang|Jensen Huang.{0,20}(?:CEO|chief executive).{0,10}NVIDIA)', note='The post names Huang but does not state his job title.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

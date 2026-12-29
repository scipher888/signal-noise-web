import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-unverified-rumor', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Nvidia rumor', 'quote': 'an unverified Nvidia open-weight rumor'}


def check(ctx):
    return ctx.require('kcapitalx', r'NVIDIA.S OPEN-WEIGHT AI MODEL ALLEGEDLY', r'These claims remain unverified')


if __name__ == '__main__':
    run_cli(CLAIM, check)

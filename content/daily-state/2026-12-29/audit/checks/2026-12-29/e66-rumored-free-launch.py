import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e66-rumored-free-launch', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Nvidia rumor', 'quote': 'could launch free in February'}


def check(ctx):
    return ctx.require('kcapitalx', r'Could debut in February with its weights released for FREE', r'These claims remain unverified', note='Free refers to the rumored weights, not hosted access.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

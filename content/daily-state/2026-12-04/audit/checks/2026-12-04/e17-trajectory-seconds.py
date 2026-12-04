import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-trajectory-seconds', 'artifact': 'episode', 'type': 'number', 'story': 'Crashtral', 'quote': 'Crashtral predicts a full crash trajectory in seconds'}


def check(ctx):
    return ctx.require('mistral', r'Crashtral predicts a vehicle.s full crash trajectory in a frontal impact scenario', r'it provides crash predictions in seconds')


if __name__ == '__main__':
    run_cli(CLAIM, check)

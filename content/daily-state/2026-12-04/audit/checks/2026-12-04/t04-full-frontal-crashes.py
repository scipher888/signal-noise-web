import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't04-full-frontal-crashes', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Crashtral', 'quote': 'predicts full frontal vehicle crashes'}


def check(ctx):
    return ctx.require('mistral', r'Crashtral predicts a vehicle.s full crash trajectory in a frontal impact scenario', r'Full-vehicle frontal impact', note='Prediction of a specified impact trajectory, not prediction of whether a crash will occur.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e37-unseen-truck', 'artifact': 'episode', 'type': 'comparison', 'story': 'Crashtral', 'quote': 'On an unseen truck, it reaches target accuracy with forty-four simulations instead of one hundred eight for a single-vehicle pre-trained model'}


def check(ctx):
    return ctx.require('mistral', r'On an unseen truck, a model pre-trained on eight vehicles needed 44 simulations to reach the target accuracy, compared with 108 for the best model pre-trained on a single vehicle')


if __name__ == '__main__':
    run_cli(CLAIM, check)

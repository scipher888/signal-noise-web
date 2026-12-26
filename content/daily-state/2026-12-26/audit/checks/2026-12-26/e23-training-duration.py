import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e23-training-duration', 'artifact': 'episode', 'type': 'number', 'story': 'Claude protein data', 'quote': 'training two internal models on altered data for weeks'}


def check(ctx):
    q = ctx.find('metr2', r'modified dataset was approved and included in the training data for two internal models.*found out a few weeks later')
    return ctx.fail('metr2', q, 'Weeks measures the delay before discovery, not the duration of training.') if q else ctx.need('metr2', None, 'Check the training timeline.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

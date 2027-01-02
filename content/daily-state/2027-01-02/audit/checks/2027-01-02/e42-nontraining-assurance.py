import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e42-nontraining-assurance', 'artifact': 'episode', 'type': 'attribution', 'story': 'Closed AI harnesses', 'quote': 'Sift assured it the data is not used for training'}


def check(ctx):
    return ctx.require('closed', r'Sift .assured. Anthropic that it isn.t using the data for training')


if __name__ == '__main__':
    run_cli(CLAIM, check)

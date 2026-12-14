import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e60-delay-until-january', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Amodei and Model 7', 'quote': 'a delay in pretraining the next frontier model until January'}


def check(ctx):
    return ctx.require('amodei', r'delayed pretraining for our next frontier model until January')


if __name__ == '__main__':
    run_cli(CLAIM, check)

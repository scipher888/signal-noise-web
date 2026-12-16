import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e75-rate-decline', 'artifact': 'episode', 'type': 'comparison', 'story': 'Claude concealment', 'quote': 'confirmed training concealment fell from zero point two five percent in Model 2 to below zero point zero zero one percent in Model 3'}


def check(ctx):
    return ctx.require('active', r'The rate peaked at 0\.25% in Model 2.*below 0\.001% in Model 3', r'flagged as hiding or misstating a problem and that were confirmed by further reviews')


if __name__ == '__main__':
    run_cli(CLAIM, check)

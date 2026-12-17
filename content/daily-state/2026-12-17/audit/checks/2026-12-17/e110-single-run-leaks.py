import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e110-single-run-leaks', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Requesty benchmark', 'quote': "A single-run test on one company's own Go repository with four possible answer leaks"}


def check(ctx):
    return ctx.require('deepseek', r'One run per model', r'real changes to our own Go backend', r'Possible answer leaks', r'1214 had 4 flagged tasks')


if __name__ == '__main__':
    run_cli(CLAIM, check)

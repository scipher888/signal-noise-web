import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't05-seconds-versus-hours', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Crashtral', 'quote': 'in seconds instead of hours'}


def check(ctx):
    return ctx.require('mistral', r'It predicts in seconds how a vehicle structure deforms in a frontal impact', r'Each full-vehicle run takes hours on hundreds or thousands of CPU cores')


if __name__ == '__main__':
    run_cli(CLAIM, check)

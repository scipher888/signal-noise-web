import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e30-has-a-point', 'artifact': 'episode', 'type': 'opinion', 'story': 'Compute thresholds', 'quote': 'He has a point.'}


def check(ctx):
    return ctx.need('krishnanrohit', ctx.find('krishnanrohit', r'If the regulation does not tell you what passing means'), 'Editorial agreement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

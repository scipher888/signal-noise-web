import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't18-executive-criticism', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Anthropic pretraining policy', 'quote': 'Nvidia and Elon Musk criticized broad research restrictions'}


def check(ctx):
    return ctx.require('anthropic', r'An Nvidia X account posted.*Trying to restrict research confuses us', r'the blast radius.*not directly competitive with Anthropic.*Elon Musk wrote')


if __name__ == '__main__':
    run_cli(CLAIM, check)

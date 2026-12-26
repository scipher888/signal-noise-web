import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't05-douglas-affiliation', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Opus training data', 'quote': "Anthropic's Sholto Douglas"}


def check(ctx):
    return ctx.require('opus', r'Anthropic scaling researcher Sholto Douglas')


if __name__ == '__main__':
    run_cli(CLAIM, check)

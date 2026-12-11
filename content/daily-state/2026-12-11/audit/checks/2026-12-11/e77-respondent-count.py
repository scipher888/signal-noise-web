import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e77-respondent-count', 'artifact': 'episode', 'type': 'number', 'story': 'Anthropic public survey', 'quote': 'four hundred ninety thousand people'}


def check(ctx):
    return ctx.require('anthropic2', r'we interviewed 490,074 people', note='490,074 rounds to 490,000 to the nearest thousand.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

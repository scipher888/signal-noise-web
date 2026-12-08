import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e08-baseline-sample', 'artifact': 'episode', 'type': 'number', 'story': 'MIT–Anthropic trial', 'quote': 'Out of twelve hundred eight qualified academics, two hundred forty-eight already used coding agents'}


def check(ctx):
    return ctx.require('anthropic', r'targeting quantitative social scientists actively engaged in research', r'1,208 respondents qualified for the study', r'Of these, 248 were already using coding agents')


if __name__ == '__main__':
    run_cli(CLAIM, check)

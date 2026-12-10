import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e31-fifth-teaspoon', 'artifact': 'episode', 'type': 'comparison', 'story': 'Indirect water', 'quote': 'about a fifth of a teaspoon'}


def check(ctx):
    return ctx.require('openai', r'Median: 0\.91 milliliters, about a fifth of a teaspoon')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e15-october-adoption', 'artifact': 'episode', 'type': 'number', 'story': 'MIT–Anthropic trial', 'quote': 'By October, forty-six percent remained regular users'}


def check(ctx):
    return ctx.require('anthropic', r'By October, months after their free trial ended, 46% of the treated group were regularly using coding agents')


if __name__ == '__main__':
    run_cli(CLAIM, check)

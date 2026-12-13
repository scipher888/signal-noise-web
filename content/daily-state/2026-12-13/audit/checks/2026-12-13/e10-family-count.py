import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e10-family-count', 'artifact': 'episode', 'type': 'number', 'story': 'AI math manuscripts', 'quote': 'grouped into three hundred seventy-nine families'}


def check(ctx):
    return ctx.require('openai2', r'organized into 379 families')


if __name__ == '__main__':
    run_cli(CLAIM, check)

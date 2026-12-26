import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e32-active-parameters', 'artifact': 'episode', 'type': 'number', 'story': 'Ling-3.3-flash', 'quote': 'twenty-five billion active per token'}


def check(ctx):
    return ctx.require('ling', r'25B active per token')


if __name__ == '__main__':
    run_cli(CLAIM, check)

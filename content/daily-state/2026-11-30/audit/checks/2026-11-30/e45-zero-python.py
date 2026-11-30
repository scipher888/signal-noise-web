import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e45-zero-python', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Selune', 'quote': 'a zero-Python engineering platform'}


def check(ctx):
    return ctx.require('selune', r'zero Python\) agentic engineering platform')


if __name__ == '__main__':
    run_cli(CLAIM, check)

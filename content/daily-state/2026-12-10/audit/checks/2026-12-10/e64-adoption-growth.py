import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e64-adoption-growth', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Interpreting estimates', 'quote': 'total use can still grow as adoption expands'}


def check(ctx):
    return ctx.require('openai', r'total use can still grow as more people use our products and ask more of them')


if __name__ == '__main__':
    run_cli(CLAIM, check)

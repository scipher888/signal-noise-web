import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e55-six-runs', 'artifact': 'episode', 'type': 'number', 'story': 'Silent Earth', 'quote': 'across all six Silent Earth runs'}


def check(ctx):
    return ctx.require('silent', r'6 out of 6 autonomous self-organization on Silent Earth')


if __name__ == '__main__':
    run_cli(CLAIM, check)

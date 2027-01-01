import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e114-context-length', 'artifact': 'episode', 'type': 'number', 'story': 'River one', 'quote': 'native one million token context'}


def check(ctx):
    return ctx.require('river', r'with a native 1M-token context')


if __name__ == '__main__':
    run_cli(CLAIM, check)

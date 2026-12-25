import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e157-single-commit', 'artifact': 'episode', 'type': 'number', 'story': 'Anthropic notes', 'quote': 'a single commit'}


def check(ctx):
    return ctx.require('anthropic', r'a single "Initial release" commit')


if __name__ == '__main__':
    run_cli(CLAIM, check)

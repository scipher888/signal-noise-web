import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e60-tuesday-release', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic notes', 'quote': 'posted Tuesday'}


def check(ctx):
    return ctx.require('anthropic', r'The repo went live Tuesday')


if __name__ == '__main__':
    run_cli(CLAIM, check)

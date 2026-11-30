import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e18-context-percent', 'artifact': 'episode', 'type': 'number', 'story': 'Bottega', 'quote': 'context nears ninety percent'}


def check(ctx):
    return ctx.require('bottega', r'request would pass 90% of the context')


if __name__ == '__main__':
    run_cli(CLAIM, check)

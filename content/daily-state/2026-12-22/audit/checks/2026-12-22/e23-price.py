import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e23-price', 'artifact': 'episode', 'type': 'comparison', 'story': 'Claude release', 'quote': 'at unchanged prices'}


def check(ctx):
    return ctx.require('anthropic', r'Both models are priced the same as their predecessors: Opus 5\.6')


if __name__ == '__main__':
    run_cli(CLAIM, check)

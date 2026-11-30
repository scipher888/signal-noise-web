import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-summary', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Bottega', 'quote': 'then pause to ask a model to summarize it when space runs out'}


def check(ctx):
    return ctx.require('bottega', r'when it no longer fits, a model compresses it:\s*a\s+long call')


if __name__ == '__main__':
    run_cli(CLAIM, check)

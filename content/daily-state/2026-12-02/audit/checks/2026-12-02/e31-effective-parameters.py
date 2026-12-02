import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e31-effective-parameters', 'artifact': 'episode', 'type': 'number', 'story': 'CellGemma', 'quote': 'carries four point five billion effective parameters'}


def check(ctx):
    return ctx.require('deepmind', r'Effective Parameters\s+4\.5B\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)

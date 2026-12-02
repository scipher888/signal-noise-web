import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e39-background-gene-count', 'artifact': 'episode', 'type': 'number', 'story': 'CellGemma', 'quote': 'thousands of steady background genes'}


def check(ctx):
    return ctx.require('deepmind', r'\bthousands of (?:steady|unchanged|stable) (?:background )?genes\b', note='The number of input genes and vocabulary size do not count steady background genes.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

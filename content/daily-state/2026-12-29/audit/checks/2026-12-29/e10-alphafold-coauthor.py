import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e10-alphafold-coauthor', 'artifact': 'episode', 'type': 'attribution', 'story': 'Foldseek and Claude', 'quote': 'AlphaFold two co-author'}


def check(ctx):
    return ctx.require('steinegger', r'Steinegger is also a co-author of the AlphaFold2 paper')


if __name__ == '__main__':
    run_cli(CLAIM, check)

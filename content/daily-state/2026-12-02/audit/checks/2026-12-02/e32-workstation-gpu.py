import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e32-workstation-gpu', 'artifact': 'episode', 'type': 'qualifier', 'story': 'CellGemma', 'quote': 'a research lab can run it on one modern workstation GPU'}


def check(ctx):
    return ctx.require('googledeepmind', r'it runs on one workstation GPU', note='This is a reply’s claim; it does not specify a GPU model or memory requirement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

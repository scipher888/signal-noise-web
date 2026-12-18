import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e25-model-verification', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude Conjectures', 'quote': 'that Model 7 paper claim was not independently verified'}


def check(ctx):
    return ctx.require('kimmonismus', r'citing figures from Anthropic.s own technical paper; not independent verification', note='This describes the evidence in the scan, not all possible verification elsewhere.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

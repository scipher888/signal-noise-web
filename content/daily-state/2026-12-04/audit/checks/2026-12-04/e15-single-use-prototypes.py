import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e15-single-use-prototypes', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Crashtral', 'quote': 'physical crash tests destroy prototypes'}


def check(ctx):
    return ctx.require('mistral', r'Physical crash tests.*(?:destroy|destructively test).*prototype', note='Single-use establishes that the prototype cannot be reused for another test, not necessarily that it is destroyed.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e73-truss-verification-shift', 'artifact': 'episode', 'type': 'comparison', 'story': 'Truss', 'quote': 'Truss pushes further, assuming agents write the code while humans inspect contracts'}


def check(ctx):
    return ctx.require('btaylor', r'Truss takes this idea a few steps further, formally verifying behaviors well beyond memory management', r'Truss, in contrast, assumes code is no longer written by hand, but instead written by AI agents', r'Optimize for human verification', r'The atomic unit of a Truss package is a contract', note='These are design goals, not evidence of actual human review practices.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

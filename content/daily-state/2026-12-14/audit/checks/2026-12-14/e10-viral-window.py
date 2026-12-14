import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e10-viral-window', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Tracebit game traps', 'quote': 'went viral on X in the last twenty-four hours'}


def check(ctx):
    return ctx.require('framing', r'went viral on X.*(?:24|twenty-four) hours')


if __name__ == '__main__':
    run_cli(CLAIM, check)

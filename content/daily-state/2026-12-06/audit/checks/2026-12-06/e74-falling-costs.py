import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e74-falling-costs', 'artifact': 'episode', 'type': 'comparison', 'story': 'AI geopolitics', 'quote': 'falling costs'}


def check(ctx):
    return ctx.require('us', r'He said the cost of a given level of intelligence is falling about', note='Supports the trend as Graylin’s assertion, not as an independently measured fact.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

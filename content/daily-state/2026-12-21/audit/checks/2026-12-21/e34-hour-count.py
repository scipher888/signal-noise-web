import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e34-hour-count', 'artifact': 'episode', 'type': 'number', 'story': 'DeClaude backlash', 'quote': 'the past twenty-four hours'}


def check(ctx):
    return ctx.require('framing', r'\b(?:past|last) (?:24|twenty-four) hours\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)

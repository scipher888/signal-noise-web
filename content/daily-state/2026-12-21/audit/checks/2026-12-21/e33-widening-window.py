import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e33-widening-window', 'artifact': 'episode', 'type': 'comparison', 'story': 'DeClaude backlash', 'quote': 'widened over the past twenty-four hours'}


def check(ctx):
    return ctx.require('framing', r'backlash widen\w*.*(?:24|twenty-four)[ -]hours')


if __name__ == '__main__':
    run_cli(CLAIM, check)

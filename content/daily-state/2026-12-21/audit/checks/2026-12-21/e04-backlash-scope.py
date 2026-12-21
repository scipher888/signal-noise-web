import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e04-backlash-scope', 'artifact': 'episode', 'type': 'comparison', 'story': 'DeClaude backlash', 'quote': 'the DeClaude backlash widening to tech executives and effort-cut complaints'}


def check(ctx):
    return ctx.require('framing', r'DeClaude backlash widens to high-spend cancellations, Nvidia/Musk pushback, and Claude Code effort-cut complaints')


if __name__ == '__main__':
    run_cli(CLAIM, check)

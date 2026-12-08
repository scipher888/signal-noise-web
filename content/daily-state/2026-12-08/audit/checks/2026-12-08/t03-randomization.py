import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't03-randomization', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Claude Code trial', 'quote': 'randomized trial'}


def check(ctx):
    return ctx.require('anthropic', r'launched a randomized controlled trial in which we randomly assigned access to Claude Code')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't02-trial-team', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Claude Code trial', 'quote': 'MIT and Anthropic randomized trial'}


def check(ctx):
    return ctx.require('framing', r'Preregistered randomized controlled trial by Anthropic and MIT researchers')


if __name__ == '__main__':
    run_cli(CLAIM, check)

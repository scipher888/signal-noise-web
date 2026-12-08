import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e07-trial-duration', 'artifact': 'episode', 'type': 'number', 'story': 'MIT–Anthropic trial', 'quote': 'six-month randomized controlled trial'}


def check(ctx):
    return ctx.require('anthropic', r'launched a randomized controlled trial', r'surveyed them and a control group over the following six months')


if __name__ == '__main__':
    run_cli(CLAIM, check)

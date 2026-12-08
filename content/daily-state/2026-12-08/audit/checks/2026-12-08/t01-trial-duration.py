import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't01-trial-duration', 'artifact': 'takeaways', 'type': 'number', 'story': 'Claude Code trial', 'quote': 'six-month'}


def check(ctx):
    return ctx.require('anthropic', r'surveyed them and a control group over the following six months')


if __name__ == '__main__':
    run_cli(CLAIM, check)

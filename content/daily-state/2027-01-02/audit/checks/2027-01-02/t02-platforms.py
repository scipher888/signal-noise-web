import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't02-platforms', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Claude title sharing', 'quote': 'Claude web and desktop apps'}


def check(ctx):
    return ctx.require('closed', r'sending chat, project, and artifact titles from Claude.s web and desktop apps')


if __name__ == '__main__':
    run_cli(CLAIM, check)

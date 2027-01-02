import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't03-title-types', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Claude title sharing', 'quote': 'chat, project, and artifact titles'}


def check(ctx):
    return ctx.require('closed', r'Anthropic admitted to sending chat, project, and artifact titles')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e02-email-estimate', 'artifact': 'episode', 'type': 'attribution', 'story': 'Early estimates', 'quote': 'One early estimate claimed a short email cost a bottle of water'}


def check(ctx):
    return ctx.require('openai', r'Early on, some estimates suggested that generating a single 100-word email used the equivalent of a bottle of water')


if __name__ == '__main__':
    run_cli(CLAIM, check)

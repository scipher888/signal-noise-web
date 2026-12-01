import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't04-five-months', 'artifact': 'takeaways', 'type': 'number', 'story': 'AI in multiplayer firms', 'quote': 'five-month'}


def check(ctx):
    return ctx.require('mollick', r'placed an AI teammate on more than 20 real teams for five months')


if __name__ == '__main__':
    run_cli(CLAIM, check)

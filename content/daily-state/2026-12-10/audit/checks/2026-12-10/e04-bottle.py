import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e04-bottle', 'artifact': 'episode', 'type': 'number', 'story': 'Early estimates', 'quote': 'a bottle of water'}


def check(ctx):
    return ctx.require('openai', r'100-word email used the equivalent of a bottle of water')


if __name__ == '__main__':
    run_cli(CLAIM, check)

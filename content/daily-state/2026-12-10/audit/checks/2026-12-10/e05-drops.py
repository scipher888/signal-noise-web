import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-drops', 'artifact': 'episode', 'type': 'number', 'story': 'Early estimates', 'quote': 'five drops'}


def check(ctx):
    return ctx.require('openai', r'five drops of water.*?for a typical prompt')


if __name__ == '__main__':
    run_cli(CLAIM, check)

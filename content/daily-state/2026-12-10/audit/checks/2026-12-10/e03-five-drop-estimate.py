import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e03-five-drop-estimate', 'artifact': 'episode', 'type': 'attribution', 'story': 'Early estimates', 'quote': 'Another claimed five drops'}


def check(ctx):
    return ctx.require('openai', r'More recently, AI companies have published much smaller numbers, like five drops of water.*?for a typical prompt', note='This is a later company estimate for a typical prompt, not another estimate for the same email.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

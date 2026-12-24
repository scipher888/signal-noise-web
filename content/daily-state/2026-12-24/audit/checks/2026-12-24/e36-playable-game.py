import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e36-playable-game', 'artifact': 'episode', 'type': 'attribution', 'story': 'GPT-Ada showcase', 'quote': 'converting an animated film world into a playable game'}


def check(ctx):
    return ctx.require('openai', r'turn the world of an animated film into a playable game')


if __name__ == '__main__':
    run_cli(CLAIM, check)

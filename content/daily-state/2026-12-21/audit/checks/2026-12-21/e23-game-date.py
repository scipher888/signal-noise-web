import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e23-game-date', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM1 incident', 'quote': 'employees interacted with the game on December 19th'}


def check(ctx):
    return ctx.require('openai', r'On December 19, several OpenAI employees interacted with the agents through the game.s website')


if __name__ == '__main__':
    run_cli(CLAIM, check)

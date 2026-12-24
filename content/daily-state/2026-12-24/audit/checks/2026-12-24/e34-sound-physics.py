import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e34-sound-physics', 'artifact': 'episode', 'type': 'attribution', 'story': 'GPT-Ada showcase', 'quote': 'matching sound effects to scene physics'}


def check(ctx):
    return ctx.require('openai', r'match sound effects to the action on screen, down to the timing and physics of each movement')


if __name__ == '__main__':
    run_cli(CLAIM, check)

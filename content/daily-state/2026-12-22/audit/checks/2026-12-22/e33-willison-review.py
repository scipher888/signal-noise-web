import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e33-willison-review', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude release', 'quote': 'Simon Willison praised its 3D simulations and free-tier value'}


def check(ctx):
    return ctx.require('anthropic2', r'It took.{0,100}physics of the animation are credible.{0,100}very seriously', r'Sonnet 5\.6 now represents the frontier in terms of freely available models')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't02-single-versus-multiplayer', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'AI in multiplayer firms', 'quote': 'a single-player tool inside multiplayer firms'}


def check(ctx):
    return ctx.require('mollick', r'AI is still a single-player technology', r'Organizations do not work that way; their whole point is to be more than the sum of their parts')


if __name__ == '__main__':
    run_cli(CLAIM, check)

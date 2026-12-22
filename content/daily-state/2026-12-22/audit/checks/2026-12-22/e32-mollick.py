import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e32-mollick', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude release', 'quote': 'Ethan Mollick called the takeoff obvious'}


def check(ctx):
    return ctx.require('emollick', r'@emollick: I had a chance to try Opus 5\.6 before release.{0,20}the takeoff in AI ability is now obvious')


if __name__ == '__main__':
    run_cli(CLAIM, check)

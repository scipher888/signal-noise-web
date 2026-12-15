import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e33-octopus-creator', 'artifact': 'episode', 'type': 'attribution', 'story': 'Silent Earth', 'quote': 'Octopus OS developer vechen'}


def check(ctx):
    return ctx.require('framing', r'Octopus OS creator vechen')


if __name__ == '__main__':
    run_cli(CLAIM, check)

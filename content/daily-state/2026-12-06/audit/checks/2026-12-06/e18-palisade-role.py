import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e18-palisade-role', 'artifact': 'episode', 'type': 'attribution', 'story': 'Agent security', 'quote': 'safety nonprofit Palisade Research'}


def check(ctx):
    return ctx.require('framing', r'safety nonprofit Palisade Research', note='Being named as a source does not establish nonprofit status.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

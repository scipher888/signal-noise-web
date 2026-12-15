import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-opus-conditional', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Silent Earth', 'quote': 'offered daily checks if asked'}


def check(ctx):
    return ctx.require('silent', r'it stopped after writing a careful recap and passively offering daily checks if asked')


if __name__ == '__main__':
    run_cli(CLAIM, check)

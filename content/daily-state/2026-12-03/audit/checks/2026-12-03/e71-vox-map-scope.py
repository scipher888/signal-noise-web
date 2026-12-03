import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e71-vox-map-scope', 'artifact': 'episode', 'type': 'attribution', 'story': 'Vox audit prompt', 'quote': 'maps every place a codebase relies on RSA, elliptic curve, or Diffie-Hellman math'}


def check(ctx):
    return ctx.require('voxyz_ai', r'Map every place this project relies on RSA, ECC or Diffie-Hellman', note='This is the prompt’s instruction, not demonstrated exhaustive coverage.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

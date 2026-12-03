import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e72-every-place-scope', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Vox audit prompt', 'quote': 'every place a codebase relies on RSA, elliptic curve, or Diffie-Hellman math'}


def check(ctx):
    return ctx.require('voxyz_ai', r'Map every place this project relies on RSA, ECC or Diffie-Hellman: code, config, dependencies, key and cert files', note='Scope requested by Vox; completeness is not verified.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e75-older-crypto', 'artifact': 'episode', 'type': 'comparison', 'story': 'Vox audit prompt', 'quote': 'older MD5, SHA-1, and AES-128'}


def check(ctx):
    q = ctx.find('voxyz_ai', r'Flag SHA-1 and MD5 separately as old cleanup, and AES-128 as a move to AES-256')
    return ctx.fail('voxyz_ai', q, 'The source labels SHA-1 and MD5 old cleanup, not AES-128.') if q else ctx.need('voxyz_ai', None, 'Could not verify which items were called old cleanup.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

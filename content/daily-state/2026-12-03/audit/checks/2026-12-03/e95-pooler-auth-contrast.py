import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e95-pooler-auth-contrast', 'artifact': 'episode', 'type': 'comparison', 'story': 'Audit case study', 'quote': 'passed post-quantum checks on its Postgres pooler while failing on its managed auth host'}


def check(ctx):
    return ctx.require('pqc2', r'The managed Postgres pooler.*passed X25519MLKEM768.*while the same vendor.s Managed Auth host.*failed \(classical X25519 only\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)

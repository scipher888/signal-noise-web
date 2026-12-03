import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e94-anonymized-vendor-result', 'artifact': 'episode', 'type': 'attribution', 'story': 'Audit case study', 'quote': 'an anonymized software team found its database vendor passed post-quantum checks on its Postgres pooler while failing on its managed auth host'}


def check(ctx):
    return ctx.require('pqc2', r'here is an anonymized audit of PulseMetrics', r'The managed Postgres pooler.*passed X25519MLKEM768.*same vendor.s Managed Auth host.*failed \(classical X25519 only\)', note='This is the repository author’s report of the anonymized stack audit.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e56-internal-crypto-reports', 'artifact': 'episode', 'type': 'attribution', 'story': 'Capability debate', 'quote': 'pointing to reports of internal-only models tackling RSA and elliptic curve math'}


def check(ctx):
    return ctx.require('dwarkesh_sp', r'\(internal-only\) models which have apparently found ways to break RSA and elliptic curve cryptography', note='Patel presents this as apparent, not confirmed.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

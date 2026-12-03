import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e102-signature-threat', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Migration priorities', 'quote': 'digital signatures like RSA and Ed25519 certificates require a live break at verification time'}


def check(ctx):
    return ctx.require('pqc2', r'Digital Signatures \(RSA, ECDSA, Ed25519 certs, webhooks, signed URLs\)', r'Requires a live quantum computer at verification time to forge \(not HNDL\)', note='This is the README’s quantum-forgery threat model, not a claim about every way signatures can fail.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

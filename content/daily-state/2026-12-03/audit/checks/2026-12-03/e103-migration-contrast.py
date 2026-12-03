import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e103-migration-contrast', 'artifact': 'episode', 'type': 'comparison', 'story': 'Migration priorities', 'quote': 'Symmetric encryption like AES-256 and SHA-256 hashing are already quantum-safe, while digital signatures like RSA and Ed25519 certificates require a live break at verification time'}


def check(ctx):
    return ctx.require('pqc2', r'Symmetric Encryption & Hashes \(AES-256-GCM.*SHA-256/512', r'Already Quantum-Safe', r'Digital Signatures \(RSA, ECDSA, Ed25519 certs', r'Requires a live quantum computer at verification time to forge \(not HNDL\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)

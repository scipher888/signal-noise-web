import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e101-symmetric-and-hash', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Migration priorities', 'quote': 'Symmetric encryption like AES-256 and SHA-256 hashing are already quantum-safe'}


def check(ctx):
    return ctx.require('pqc2', r'Symmetric Encryption & Hashes \(AES-256-GCM, ChaCha20-Poly1305, HMAC-SHA256, SHA-256/512, HKDF\)', r'Already Quantum-Safe', note='The README uses quantum-safe as a posture label, not a guarantee against every attack.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

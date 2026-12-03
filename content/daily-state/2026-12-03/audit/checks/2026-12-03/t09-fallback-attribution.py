import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't09-fallback-attribution', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Hybrid TLS fallback', 'quote': 'An open-source post-quantum audit skill and TLS prober highlights that even when cloud servers support hybrid X25519 and ML-KEM 768 key exchange, older client runtimes like Node 22 and Ubuntu 24.04 OpenSSL 3.0 silently fall back to classical encryption'}


def check(ctx):
    return ctx.require('pqc2', r'Licensed under the MIT License', r'An agent skill \(SKILL\.md\) and read-only TLS prober', r'Even when your cloud edge.*support hybrid X25519MLKEM768.*Vercel Node 22 / OpenSSL 3\.0, Ubuntu 24\.04 Python OpenSSL 3\.0.*silently fall back to classical X25519', note='The examples concern outbound runtimes in the author’s documented configurations; X25519 is key exchange.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't17-classical-client-fallback', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Hybrid TLS fallback', 'quote': 'older client runtimes like Node 22 and Ubuntu 24.04 OpenSSL 3.0 silently fall back to classical encryption'}


def check(ctx):
    return ctx.require('pqc2', r'outbound client runtimes \(Vercel Node 22 / OpenSSL 3\.0, Ubuntu 24\.04 Python OpenSSL 3\.0.*silently fall back to classical X25519', note='The documented downgrade is in key exchange, in the configurations named by the author.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

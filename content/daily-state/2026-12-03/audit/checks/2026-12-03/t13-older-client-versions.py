import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't13-older-client-versions', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Hybrid TLS fallback', 'quote': 'older client runtimes like Node 22 and Ubuntu 24.04 OpenSSL 3.0'}


def check(ctx):
    return ctx.require('pqc2', r'outbound client runtimes \(Vercel Node 22 / OpenSSL 3\.0, Ubuntu 24\.04 Python OpenSSL 3\.0', r'Node 22\.x ships OpenSSL 3\.0\.x \(no ML-KEM\)', r'Ubuntu 24\.04 ships 3\.0\.13.*classical-only', note='Older relative to the documented hybrid-capable runtimes, not a claim about OS release age.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

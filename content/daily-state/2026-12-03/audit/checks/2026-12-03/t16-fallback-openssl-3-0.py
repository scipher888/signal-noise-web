import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't16-fallback-openssl-3-0', 'artifact': 'takeaways', 'type': 'number', 'story': 'Hybrid TLS fallback', 'quote': 'OpenSSL 3.0'}


def check(ctx):
    return ctx.require('pqc2', r'Ubuntu 24\.04 Python OpenSSL 3\.0\b.*silently fall back')


if __name__ == '__main__':
    run_cli(CLAIM, check)

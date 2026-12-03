import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e89-openssl-version-gap', 'artifact': 'episode', 'type': 'number', 'story': 'Runtime compatibility', 'quote': 'OpenSSL 3.0 instead of 3.5'}


def check(ctx):
    return ctx.require('pqc2', r'Ubuntu 24\.04 Python OpenSSL 3\.0\b', r'Requires OpenSSL 3\.5\+', note='Checks both the shipped version family and the prober minimum.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

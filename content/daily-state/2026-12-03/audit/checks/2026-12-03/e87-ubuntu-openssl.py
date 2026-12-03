import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e87-ubuntu-openssl', 'artifact': 'episode', 'type': 'comparison', 'story': 'Runtime compatibility', 'quote': 'Ubuntu 24.04 ships OpenSSL 3.0 instead of 3.5'}


def check(ctx):
    return ctx.require('pqc2', r'Ubuntu 24\.04 ships 3\.0\.13.*system Python & libpq are classical-only', r'read-only OpenSSL 3\.5\+/4\.x prober', note='The shipped version is 3.0.13; the prober requires the newer line.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

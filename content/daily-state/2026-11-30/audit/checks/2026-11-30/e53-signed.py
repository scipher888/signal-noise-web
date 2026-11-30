import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-signed', 'artifact': 'episode', 'type': 'attribution', 'story': 'Selune', 'quote': 'It also issues signed freshness leases'}


def check(ctx):
    return ctx.require('selune', r'issuing HMAC-SHA-256 freshness leases')


if __name__ == '__main__':
    run_cli(CLAIM, check)

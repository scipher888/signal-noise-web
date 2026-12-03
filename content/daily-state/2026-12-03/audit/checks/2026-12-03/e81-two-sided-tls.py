import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e81-two-sided-tls', 'artifact': 'episode', 'type': 'number', 'story': 'Post-quantum audit tool', 'quote': 'TLS is a two-sided handshake.'}


def check(ctx):
    return ctx.require('pqc2', r'TLS is a two-sided handshake')


if __name__ == '__main__':
    run_cli(CLAIM, check)

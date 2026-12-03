import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e97-case-node-version', 'artifact': 'episode', 'type': 'number', 'story': 'Audit case study', 'quote': 'Node 22'}


def check(ctx):
    return ctx.require('pqc2', r'Prisma.s Rust engine negotiated X25519MLKEM768.*ran on Node 22.s OpenSSL 3\.0')


if __name__ == '__main__':
    run_cli(CLAIM, check)

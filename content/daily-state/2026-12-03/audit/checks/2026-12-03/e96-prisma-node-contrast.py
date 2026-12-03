import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e96-prisma-node-contrast', 'artifact': 'episode', 'type': 'comparison', 'story': 'Audit case study', 'quote': "Prisma's Rust engine passed while Node 22 API calls quietly downgraded"}


def check(ctx):
    return ctx.require('pqc2', r'Prisma.s Rust engine negotiated X25519MLKEM768, while every other outbound Vercel HTTPS call.*ran on Node 22.s OpenSSL 3\.0 and silently fell back to classical X25519')


if __name__ == '__main__':
    run_cli(CLAIM, check)

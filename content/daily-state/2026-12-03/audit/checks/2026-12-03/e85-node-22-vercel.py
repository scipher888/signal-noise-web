import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e85-node-22-vercel', 'artifact': 'episode', 'type': 'number', 'story': 'Runtime compatibility', 'quote': 'Node 22'}


def check(ctx):
    return ctx.require('pqc2', r'Vercel Node 22\b\s*/\s*OpenSSL 3\.0')


if __name__ == '__main__':
    run_cli(CLAIM, check)

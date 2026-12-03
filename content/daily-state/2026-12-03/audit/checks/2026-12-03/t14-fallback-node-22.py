import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't14-fallback-node-22', 'artifact': 'takeaways', 'type': 'number', 'story': 'Hybrid TLS fallback', 'quote': 'Node 22'}


def check(ctx):
    return ctx.require('pqc2', r'Vercel Node 22 / OpenSSL 3\.0.*silently fall back')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't10-conditional-server-support', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Hybrid TLS fallback', 'quote': 'even when cloud servers support hybrid X25519 and ML-KEM 768 key exchange'}


def check(ctx):
    return ctx.require('pqc2', r'Even when your cloud edge, S3 bucket, CDN, and managed Postgres pooler already support hybrid X25519MLKEM768')


if __name__ == '__main__':
    run_cli(CLAIM, check)

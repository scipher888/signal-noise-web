import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e82-cloud-hybrid-support', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Post-quantum audit tool', 'quote': 'cloud edges, S3 buckets, and managed Postgres poolers already support hybrid X25519 and ML-KEM 768 key exchange'}


def check(ctx):
    q = ctx.find('pqc2', r'Even when your cloud edge, S3 bucket, CDN, and managed Postgres pooler already support hybrid X25519MLKEM768')
    return ctx.fail('pqc2', q, 'The conditional example does not establish support across these service categories.') if q else ctx.need('pqc2', None, 'No matching service and hybrid group evidence.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e59-nitro-enclave-scope', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Ergo', 'quote': 'inside zero-data-retention AWS Nitro enclaves'}


def check(ctx):
    q = ctx.find('amazon', r'It runs on infrastructure built on AWS Nitro, which provides zero operator access')
    z = ctx.find('amazon', r'In Amazon Bedrock, Amazon Ergo runs with zero data retention')
    if q and z:
        return ctx.fail('amazon', q, 'AWS says Nitro-based infrastructure with zero operator access and separately states zero data retention on Bedrock. It does not claim execution inside Nitro Enclaves.')
    return ctx.need('amazon', q or z, 'Verify enclave execution separately from Nitro infrastructure and retention policy.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

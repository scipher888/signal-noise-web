import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e82-single-card-versus-cloud', 'artifact': 'episode', 'type': 'comparison', 'story': 'Open-weight AI', 'quote': 'The gap between four dollars on one card and a trillion parameters in the cloud'}


def check(ctx):
    q = ctx.find('pocketrl', r'on a single RTX 5090 for just \$4\.71\b')
    if q and ctx.find('jeffbezos', r'1\.1 trillion parameter mixture-of-experts model') and ctx.find('amazon', r'run on Amazon Bedrock or deploy yourself'):
        return ctx.fail('pocketrl', q, 'The one-card run cost $4.71, not $4. To the nearest whole dollar it is $5. Ergo is available in the cloud but is not cloud-only.')
    return ctx.need('pocketrl', q, 'Verify the stated cost, parameter scale, and deployment setting.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e02-cloud-weight-size', 'artifact': 'episode', 'type': 'number', 'story': 'Daily State of AI', 'quote': 'six hundred twenty-six gigabytes of weights built for an enterprise cloud'}


def check(ctx):
    q = ctx.find('amazon', r'\b626\s*(?:GB|gigabytes)\b.*\bweights\b|\bweights\b.*\b626\s*(?:GB|gigabytes)\b')
    return ctx.need('amazon', q or ctx.find('amazon', r'run on Amazon Bedrock or deploy yourself'), 'Verify the weight size and the claimed enterprise-cloud design intent; Bedrock availability alone establishes neither.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

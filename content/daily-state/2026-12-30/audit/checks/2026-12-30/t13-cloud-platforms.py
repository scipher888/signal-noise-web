import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't13-cloud-platforms', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Anthropic retention terms', 'quote': 'across cloud platforms'}


def check(ctx):
    return ctx.require('anthropic2', r'on every platform where these models are offered', r'AWS Bedrock, Google Cloud or Microsoft Foundry')


if __name__ == '__main__':
    run_cli(CLAIM, check)

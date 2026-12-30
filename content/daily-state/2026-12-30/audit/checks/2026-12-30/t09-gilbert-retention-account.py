import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't09-gilbert-retention-account', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Anthropic retention terms', 'quote': "Arlo Gilbert highlighted that Anthropic's updated support terms retain prompts and outputs for 30 days on covered models including Opus 5.6 across cloud platforms"}


def check(ctx):
    return ctx.require('anthropic2', r'Arlo Gilbert · December 28, 2026', r'read this help article', r'"covered models," including Opus 5\.6.*keeps your prompts and outputs for 30 days.*on every platform where these models are offered', r'AWS Bedrock, Google Cloud or Microsoft Foundry', note='The linked terms are relayed by Gilbert; an earlier snapshot would establish the precise update.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

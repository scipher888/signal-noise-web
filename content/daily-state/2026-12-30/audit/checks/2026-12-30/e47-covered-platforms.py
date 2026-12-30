import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-covered-platforms', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic telemetry and retention', 'quote': 'on covered models across Claude Console, Claude Enterprise, AWS Bedrock, Google Cloud, and Microsoft Foundry'}


def check(ctx):
    return ctx.require('anthropic2', r'"covered models," including Opus 5\.6.*on every platform where these models are offered', r'Claude Console.*using Claude Code with zero data retention through Claude Enterprise', r'AWS Bedrock, Google Cloud or Microsoft Foundry')


if __name__ == '__main__':
    run_cli(CLAIM, check)

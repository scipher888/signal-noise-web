import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e45-support-platforms', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic telemetry and retention', 'quote': "Anthropic's support terms state prompts and outputs are logged for thirty days on covered models across Claude Console, Claude Enterprise, AWS Bedrock, Google Cloud, and Microsoft Foundry"}


def check(ctx):
    return ctx.require('anthropic2', r'Anthropic calls "covered models," including Opus 5\.6, it keeps your prompts and outputs for 30 days', r'Claude Console.*Claude Enterprise', r'AWS Bedrock, Google Cloud or Microsoft Foundry', note='Gilbert relays the help article; Claude Enterprise is described specifically in connection with Claude Code.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

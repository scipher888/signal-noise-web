import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e08-shared-infrastructure', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Shared AI Agents', 'quote': 'Always-on agents are moving out of single-user laptops and into shared team infrastructure'}


def check(ctx):
    return ctx.require('langchain', r'It ran locally on a laptop', r'Workplace teammates: Major AI labs also launched cloud-hosted, always-on agents', r'Multiplayer and multi-surface\. Channels bring the agent into Slack and webhook surfaces with per-person steering', note='Supports the architectural shift through examples, not an adoption rate.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e38-always-on-examples', 'artifact': 'episode', 'type': 'attribution', 'story': 'LangChain Persistent Agents', 'quote': 'LangChain points to a wave of always-on agents'}


def check(ctx):
    return ctx.require('langchain', r'Workplace teammates: Major AI labs also launched cloud-hosted, always-on agents.*Claude Duet, OpenAI Dots, and xAI.s Grok Bot', note='Supports multiple examples, not a measured adoption trend.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

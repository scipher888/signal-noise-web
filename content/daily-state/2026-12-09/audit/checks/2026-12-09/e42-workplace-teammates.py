import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e42-workplace-teammates', 'artifact': 'episode', 'type': 'qualifier', 'story': 'LangChain Persistent Agents', 'quote': "workplace teammates such as Claude Duet, OpenAI Dots, and xAI's Grok Bot"}


def check(ctx):
    return ctx.require('langchain', r'Workplace teammates: Major AI labs also launched cloud-hosted, always-on agents built primarily for knowledge work, including Claude Duet, OpenAI Dots, and xAI.s Grok Bot')


if __name__ == '__main__':
    run_cli(CLAIM, check)

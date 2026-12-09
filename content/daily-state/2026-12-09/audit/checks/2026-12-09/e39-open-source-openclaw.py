import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e39-open-source-openclaw', 'artifact': 'episode', 'type': 'qualifier', 'story': 'LangChain Persistent Agents', 'quote': 'open-source OpenClaw'}


def check(ctx):
    return ctx.require('langchain', r'OpenClaw was the first well-known agent in this category', r'The open-source project popularized the idea of an always-on, proactive personal agent')


if __name__ == '__main__':
    run_cli(CLAIM, check)

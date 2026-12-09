import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e32-reading-time', 'artifact': 'episode', 'type': 'number', 'story': 'LangChain Persistent Agents', 'quote': "LangChain's forty-two-minute white paper, Building Persistent Agents"}


def check(ctx):
    return ctx.require('langchain', r'Building Persistent Agents\s+Sydney Runkle\s+Victor Moreira\s+Harrison Chase\s+Nathan Drezner\s+December 8, 2026\s+42\s+min\b', r'In this white paper, we.ll discuss', note='42 min is the displayed reading-time estimate.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

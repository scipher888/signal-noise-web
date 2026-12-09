import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e35-vendor-blueprint', 'artifact': 'episode', 'type': 'qualifier', 'story': 'LangChain Persistent Agents', 'quote': 'the paper is a vendor blueprint pitching LangSmith Managed Agents, Deep Agents, and LangSmith Engine'}


def check(ctx):
    return ctx.require('langchain', r'In this white paper, we.ll discuss.*?how LangSmith.*?is uniquely suited', r'LangSmith Managed Agents tightly bundles the Deep Agents harness', r'Turn production traces into recommendations with Engine', r'LangSmith Engine, our agent for agent engineering')


if __name__ == '__main__':
    run_cli(CLAIM, check)

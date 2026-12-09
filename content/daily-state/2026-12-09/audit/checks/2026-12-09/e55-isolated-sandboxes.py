import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e55-isolated-sandboxes', 'artifact': 'episode', 'type': 'attribution', 'story': 'LangChain Persistent Agents', 'quote': 'LangChain argues teams must separate the reasoning loop from isolated cloud sandboxes'}


def check(ctx):
    return ctx.require('langchain', r'Since persistent agents run in the cloud, they need a sandbox: a remote, isolated computer in the cloud', r'Modern agent platforms keep the agent loop separate from the sandbox where agent-written code runs', note='This is the architectural recommendation for cloud-hosted persistent agents.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

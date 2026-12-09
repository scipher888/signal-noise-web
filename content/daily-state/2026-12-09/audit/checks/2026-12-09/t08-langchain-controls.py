import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't08-langchain-controls', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'LangSmith white paper', 'quote': 'LangChain outlines how persistent multi-user agents need isolated sandboxes, credential gateways, and kill switches'}


def check(ctx):
    return ctx.require('langchain', r'A multiplayer agent is one that can be invoked by many different users in a single session', r'Since persistent agents run in the cloud, they need a sandbox: a remote, isolated computer in the cloud', r'Tool Gateway and LangSmith Sandboxes keep third-party credentials stored in LangSmith', r'a kill switch to stop an agent.s actions only helps if you know which agent to stop', r'For agents running on LangSmith, an Agent Server kill switch can interrupt every in-flight and queued run at once', note='Architecture guidance, with the cited kill switch scoped to LangSmith-hosted agents.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

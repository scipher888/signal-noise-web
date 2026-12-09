import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e61-langsmith-control-plane', 'artifact': 'episode', 'type': 'attribution', 'story': 'Agent Control Compared', 'quote': "LangChain, meanwhile, encourages teams to store tokens, sandboxes, trace logs, and policy rules inside LangSmith's own control plane."}


def check(ctx):
    return ctx.require('langchain', r'keep third-party credentials stored in LangSmith', r'each thread gets its own LangSmith Sandbox', r'Every model and tool call routed through LLM Gateway and Tool Gateway is recorded alongside the same LangSmith traces', r'configuring policies centrally against an agent.s identity', r'We built LangSmith for this entire loop', note='Describes the recommended integrated stack; sandboxes are provisioned, not literally stored as control-plane records.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

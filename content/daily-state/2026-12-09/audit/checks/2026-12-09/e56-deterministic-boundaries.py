import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e56-deterministic-boundaries', 'artifact': 'episode', 'type': 'attribution', 'story': 'LangChain Persistent Agents', 'quote': 'move credentials, hourly spend caps, and network allowlists out of prompts into deterministic gateways'}


def check(ctx):
    q = ctx.find('langchain', r'At the sandbox boundary, LangSmith Sandboxes enforce network egress on the host outside the microVM.*default-deny allowlist')
    if q: return ctx.fail('langchain', q, 'The source puts credential handling and spend limits at gateways or proxies, but network allowlists at the sandbox host boundary.')
    return ctx.need('langchain', None, 'Need evidence that all three controls are enforced at gateways.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

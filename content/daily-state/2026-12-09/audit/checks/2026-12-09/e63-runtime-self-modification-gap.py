import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e63-runtime-self-modification-gap', 'artifact': 'episode', 'type': 'comparison', 'story': 'Agent Control Compared', 'quote': "LangChain's white paper exposes a gap between runtime controls and self-modifying behavior."}


def check(ctx):
    return ctx.require('langchain', r'Governance puts deterministic boundaries around your agents outside their prompts', r'their behavior shifts as their memory and skills evolve', r'Without observing what they actually do in production, you cannot tell whether an agent is improving over time or quietly regressing', note='Supports the distinction between enforcing boundaries and observing behavioral drift.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

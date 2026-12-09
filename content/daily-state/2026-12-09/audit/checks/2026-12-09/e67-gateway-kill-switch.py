import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e67-gateway-kill-switch', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Agent Control Compared', 'quote': 'Gateways and kill switches stop loud failures like runaway bills or unauthorized API calls.'}


def check(ctx):
    return ctx.require('langchain', r'enforces spend caps \(an hourly cap catches a retry loop before it burns through a budget\)', r'Tool Gateway blocks disallowed actions', r'For agents running on LangSmith, an Agent Server kill switch can interrupt every in-flight and queued run at once', note='Supports the stated examples for covered calls and runs, not a universal guarantee.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

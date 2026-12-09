import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't05-replace-api-keys', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Workload Authorization Grants', 'quote': 'to replace shared API keys with traceable, short-lived agent credentials'}


def check(ctx):
    return ctx.require('anthropic', r'a shared API key or a service account', r'With WAG, each agent gets its own short-lived credential', r'There are no shared keys', r'Each agent can be traced across systems')


if __name__ == '__main__':
    run_cli(CLAIM, check)

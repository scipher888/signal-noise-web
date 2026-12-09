import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e22-replaces-shared-keys', 'artifact': 'episode', 'type': 'comparison', 'story': 'Anthropic Authorization', 'quote': 'Workload Authorization Grants replace shared keys with short-lived, traceable credentials'}


def check(ctx):
    return ctx.require('anthropic', r'With WAG, each agent gets its own short-lived credential', r'There are no shared keys', r'Each agent can be traced across systems')


if __name__ == '__main__':
    run_cli(CLAIM, check)

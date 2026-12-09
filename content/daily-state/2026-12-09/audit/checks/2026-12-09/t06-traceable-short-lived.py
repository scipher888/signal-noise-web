import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't06-traceable-short-lived', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Workload Authorization Grants', 'quote': 'traceable, short-lived agent credentials'}


def check(ctx):
    return ctx.require('anthropic', r'each agent gets its own short-lived credential', r'Each agent can be traced across systems')


if __name__ == '__main__':
    run_cli(CLAIM, check)

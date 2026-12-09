import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't02-beta-support', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Workload Authorization Grants', 'quote': 'beta support'}


def check(ctx):
    return ctx.require('anthropic', r'WAG is available today as a public beta in Claude Tag and a private beta in Claude Managed Agents')


if __name__ == '__main__':
    run_cli(CLAIM, check)

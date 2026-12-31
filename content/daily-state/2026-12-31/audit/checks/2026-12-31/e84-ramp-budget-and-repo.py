import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e84-ramp-budget-and-repo', 'artifact': 'episode', 'type': 'attribution', 'story': 'Ramp audit', 'quote': 'Ramp gave each model one thousand dollars to scan a critical code repository'}


def check(ctx):
    return ctx.require('ramp', r'We gave three models \$1,000 each to scan one of Ramp’s critical infrastructure code repositories')


if __name__ == '__main__':
    run_cli(CLAIM, check)

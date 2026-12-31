import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e122-token-economics', 'artifact': 'episode', 'type': 'comparison', 'story': 'Ramp audit', 'quote': 'token economics beats marginal frontier quality in high-volume work like repository scanning'}


def check(ctx):
    return ctx.need('ramp', ctx.find('ramp', r'We gave three models \$1,000 each to scan one of Ramp’s critical infrastructure code repositories'), 'One fixed-budget benchmark does not decide the broader per-token and high-volume claim.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

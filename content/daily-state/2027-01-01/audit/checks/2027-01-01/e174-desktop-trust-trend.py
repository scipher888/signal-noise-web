import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e174-desktop-trust-trend', 'artifact': 'episode', 'type': 'comparison', 'story': 'Industry outlook', 'quote': 'keeping developer trust on the desktop is getting much harder'}


def check(ctx):
    return ctx.need('spacexsi2', ctx.find('spacexsi2', r'acute developer distrust of Anthropic'), 'No comparative time series measures the difficulty of maintaining trust.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

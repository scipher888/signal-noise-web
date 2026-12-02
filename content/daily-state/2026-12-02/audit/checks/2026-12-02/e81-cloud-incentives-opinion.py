import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e81-cloud-incentives-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Ergo', 'quote': 'cloud giants now have every incentive to fund giant open weights that drive compute demand'}


def check(ctx):
    q = ctx.find('natolambert', r'release strong models to support their cloud businesses \(or products\)')
    return ctx.need('natolambert', q, 'An analyst’s strategic judgment does not establish that cloud providers have every incentive or that compute demand will rise.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

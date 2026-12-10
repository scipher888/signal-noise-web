import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e25-under-three-percent', 'artifact': 'episode', 'type': 'comparison', 'story': 'Electricity at scale', 'quote': 'under three percent of what televisions in United States homes consume in one day'}


def check(ctx):
    return ctx.require('openai', r'less than 3% of the electricity that TVs in U\.S\. homes use on an average day')


if __name__ == '__main__':
    run_cli(CLAIM, check)

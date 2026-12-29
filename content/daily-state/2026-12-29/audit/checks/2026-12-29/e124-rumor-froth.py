import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e124-rumor-froth', 'artifact': 'episode', 'type': 'opinion', 'story': 'Nvidia rumor', 'quote': 'look like classic rumor-mill froth'}


def check(ctx):
    return ctx.need('kcapitalx', ctx.find('kcapitalx', r'These claims remain unverified'), 'Editorial characterization.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

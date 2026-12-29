import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e121-skepticism-wins', 'artifact': 'episode', 'type': 'opinion', 'story': 'Nvidia rumor', 'quote': 'skepticism wins easily until weights or benchmarks appear'}


def check(ctx):
    return ctx.need('kcapitalx', ctx.find('kcapitalx', r'These claims remain unverified'), 'Editorial judgment about the evidence threshold.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

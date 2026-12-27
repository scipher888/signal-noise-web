import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e18-closed-lab-expectation', 'artifact': 'episode', 'type': 'comparison', 'story': 'Nvidia strategy', 'quote': 'expecting closed labs to lead there'}


def check(ctx):
    return ctx.require('nvidia2', r'Huang said he fully expects those labs to stay strong at general-purpose intelligence', r'Language is the one sector where the closed labs have been ahead')


if __name__ == '__main__':
    run_cli(CLAIM, check)

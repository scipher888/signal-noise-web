import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e88-high-severity-count', 'artifact': 'episode', 'type': 'comparison', 'story': 'Ramp audit', 'quote': 'more high-severity issues'}


def check(ctx):
    return ctx.require('ramp', r'DeepSeek also found more high-severity vulnerabilities')


if __name__ == '__main__':
    run_cli(CLAIM, check)

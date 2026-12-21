import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e06-reality-check', 'artifact': 'episode', 'type': 'opinion', 'story': 'Weight-space programming', 'quote': 'an academic reality check on gradient-free weight editing'}


def check(ctx):
    return ctx.need('weight', ctx.find('weight', r'WSP functions as a format and termination repair'), 'Editorial characterization.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e20-average-score-gain', 'artifact': 'episode', 'type': 'comparison', 'story': 'Freehand', 'quote': 'five point one percentage points higher on average'}


def check(ctx):
    return ctx.require('freehand', r'Relative to first-party harnesses.*Freehand improves accuracy by \+5\.1 pp on average')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't04-score-margin', 'artifact': 'takeaways', 'type': 'number', 'story': 'Minimal agent harnesses', 'quote': 'by five point one percentage points'}


def check(ctx):
    return ctx.require('freehand', r'Relative to first-party harnesses across all 11 settings, Freehand delivers a macro-averaged gain of \+5\.1 pp')


if __name__ == '__main__':
    run_cli(CLAIM, check)

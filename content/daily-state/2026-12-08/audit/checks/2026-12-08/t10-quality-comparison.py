import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't10-quality-comparison', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Claude Code trial', 'quote': 'scored no higher on automated quality ratings'}


def check(ctx):
    return ctx.require('anthropic', r'An automated grader \(Claude Opus 5\.5\) assessed both the quality of papers', r'Treated participants, in contrast, produced papers that scored no better or worse than the control group.s')


if __name__ == '__main__':
    run_cli(CLAIM, check)

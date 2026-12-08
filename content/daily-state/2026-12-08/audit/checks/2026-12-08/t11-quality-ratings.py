import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't11-quality-ratings', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Claude Code trial', 'quote': 'automated quality ratings'}


def check(ctx):
    return ctx.require('anthropic', r'An automated grader \(Claude Opus 5\.5\) assessed both the quality of papers')


if __name__ == '__main__':
    run_cli(CLAIM, check)

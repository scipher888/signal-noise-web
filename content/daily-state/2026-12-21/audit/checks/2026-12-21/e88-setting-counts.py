import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e88-setting-counts', 'artifact': 'episode', 'type': 'comparison', 'story': 'Weight-space programming', 'quote': 'weight-space edits improved just one of twenty settings versus twelve for GRPO'}


def check(ctx):
    return ctx.require('weight', r'on questions with a parsed base answer, WSP improves only one of 20 settings, whereas GRPO improves 12', note='The comparison applies only to questions whose base answer parsed.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

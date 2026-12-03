import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e61-ahead-of-public-tests', 'artifact': 'episode', 'type': 'comparison', 'story': 'Capability debate', 'quote': 'far ahead of public tests'}


def check(ctx):
    return ctx.require('dwarkesh_sp', r'publicly deployed model is getting a non-zero score on a material science benchmark, the best internal model has developed a weapon', note='The gap is illustrated by a hypothetical, not quantified.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

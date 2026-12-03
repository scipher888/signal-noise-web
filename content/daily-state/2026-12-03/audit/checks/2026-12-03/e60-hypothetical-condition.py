import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e60-hypothetical-condition', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Capability debate', 'quote': 'if hidden models reach materials science or weapons far ahead of public tests'}


def check(ctx):
    return ctx.require('dwarkesh_sp', r'What if, in 2027, by the time a publicly deployed model is getting a non-zero score on a material science benchmark, the best internal model has developed a weapon', note='The source uses a conditional, not a prediction that this will happen.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

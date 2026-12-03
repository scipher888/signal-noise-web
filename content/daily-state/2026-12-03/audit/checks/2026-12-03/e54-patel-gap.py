import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-patel-gap', 'artifact': 'episode', 'type': 'attribution', 'story': 'Capability debate', 'quote': 'Dwarkesh Patel worried about the gap between internal capabilities and public benchmarks'}


def check(ctx):
    return ctx.require('dwarkesh_sp', r'What if, in 2027, by the time a publicly deployed model is getting a non-zero score on a material science benchmark, the best internal model has developed a weapon', r'we should just avoid ever being put in such a situation')


if __name__ == '__main__':
    run_cli(CLAIM, check)

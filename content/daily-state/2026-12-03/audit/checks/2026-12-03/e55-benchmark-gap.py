import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e55-benchmark-gap', 'artifact': 'episode', 'type': 'comparison', 'story': 'Capability debate', 'quote': 'the gap between internal capabilities and public benchmarks'}


def check(ctx):
    return ctx.require('dwarkesh_sp', r'by the time a publicly deployed model is getting a non-zero score on a material science benchmark, the best internal model has developed a weapon', note='Patel poses a hypothetical gap, not a measured one.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

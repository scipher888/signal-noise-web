import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e70-savings-qualifiers', 'artifact': 'episode', 'type': 'comparison', 'story': 'Voyager', 'quote': 'a model can design RISC-V cores and rewrite GPU kernels to slash hardware bills by more than two-thirds'}


def check(ctx):
    q = ctx.find('openai', r'could cut a \$100 million hardware bill to as little as \$28 million for the same traffic, depending on the target generation speed')
    if q:
        return ctx.fail('openai', q, 'The best-case projection is 72%, but the claim drops the benchmark, traffic, and speed conditions and implies a general savings capability.')
    return ctx.need('openai', None, 'Verify the benchmark conditions and projected savings.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e100-no-zeros', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Riemann eight K and Qwen', 'quote': 'no leak or solved Riemann zeros'}


def check(ctx):
    a = ctx.find('pshs04', r'origin rumor.*riemann zeros.*are unverified and not supported by the paper repo')
    b = ctx.find('framing', r'not a proof of the Riemann Hypothesis')
    if a and b and ctx.art_has(r'repository[^\n]*documents a standard academic release with no leak or solved Riemann zeros'):
        return ctx.ok('pshs04', a, 'Limited to what the repository documents. Scan: ' + b)
    return ctx.need('pshs04', a, 'The repository cannot establish an unrestricted negative about leaks.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

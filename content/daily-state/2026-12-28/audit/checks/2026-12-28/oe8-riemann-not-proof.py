import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe8-riemann-not-proof', 'artifact': 'episode', 'type': 'objection', 'story': 'Riemann eight K and Qwen', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'not a proof of the Riemann Hypothesis')
    if not ctx.art_has(r'not (?:a |the )?proof of the Riemann Hypothesis|(?:did not|does not|doesn.t) (?:prove|solve) the Riemann Hypothesis|no leak or solved Riemann zeros|no (?:new )?proof of the Riemann Hypothesis'):
        return ctx.fail('framing', q, 'Distinguish proof mining from a proof of the Riemann Hypothesis.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)

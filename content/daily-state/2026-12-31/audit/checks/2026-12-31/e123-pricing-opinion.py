import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e123-pricing-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Ramp audit', 'quote': 'Frontier labs cannot price security tooling at a steep premium when a hosted open model sweeps three times the codebase on the same budget'}


def check(ctx):
    q = ctx.find('ramp', r'DeepSeek identified 3 times as many potential vulnerabilities')
    return ctx.fail('ramp', q, 'The pricing prediction is opinion, but its factual premise substitutes three times the code coverage for three times the potential findings.') if q else ctx.need('ramp', None, 'Pricing prediction requires judgment; factual premise not verified.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot6-single-setup', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Monitor study', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'caution against generalizing from a single test setup')
    has = ctx.art_has(r'(?is)(?:single|one) (?:case study|test setup|monitor.agent pair).{0,350}(?:does not settle|cannot generalize|can.t generalize|not general|doesn.t establish|not necessarily apply|other monitors may)|(?:cannot|can.t|should not) generalize.{0,60}(?:single|one)')
    return ctx.ok('framing', q) if has else ctx.fail('framing', q, 'The synthetic-to-live warning is distinct from a warning not to extrapolate these results to other monitor/agent pairs.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

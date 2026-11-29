import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe6-single-setup', 'artifact': 'episode', 'type': 'objection', 'story': 'AISI monitor study', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'caution against generalizing from a single test setup')
    has = ctx.art_has(r'(?is)(?:single|one) (?:case study|test setup|monitor.agent pair).{0,130}(?:does not settle|cannot|can.t|not general|doesn.t establish)|(?:cannot|can.t|should not) generalize.{0,60}(?:single|one)')
    return ctx.ok('framing', q) if has else ctx.fail('framing', q, 'Convey the authors’ limitation on extrapolating to other setups.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

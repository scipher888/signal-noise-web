import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe12-ramp-internal-benchmark', 'artifact': 'episode', 'type': 'objection', 'story': 'Ramp audit', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported internal benchmark by Ramp')
    r = r'(?:Ramp(?: Economics Lab)?(?:.s)? (?:own|internal|in-house) (?:benchmark|test|audit)|(?:company-reported|internal|in-house) (?:Ramp )?(?:benchmark|test|audit).{0,70}Ramp|Ramp (?:reported|says) (?:it|its team|its lab) (?:ran|tested|gave))'
    return ctx.ok('framing', q) if ctx.art_has(r) else ctx.fail('framing', q, 'Identify this as Ramp’s company-reported internal benchmark.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

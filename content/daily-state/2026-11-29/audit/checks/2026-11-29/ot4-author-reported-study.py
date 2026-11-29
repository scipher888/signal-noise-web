import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot4-author-reported-study', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Monitor study', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Primary case study by UK AISI.s Red Team')
    has = ctx.art_has(r'(?is)(?:AISI|AI Security Institute|institute.s Red Team).{0,85}(?:tested|found|evaluated|reported)|case study (?:by|from).{0,60}(?:AISI|AI Security Institute)')
    return ctx.ok('framing', q) if has else ctx.fail('framing', q, 'Identify the results as the institute’s own case study.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe4-author-reported-study', 'artifact': 'episode', 'type': 'objection', 'story': 'AISI monitor study', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Primary case study by UK AISI.s Red Team')
    has = ctx.art_has(r'(?is)(?:AISI|AI Security Institute|institute.s Red Team).{0,85}(?:tested|found|evaluated|reported)|case study published.{0,75}AI Security Institute')
    return ctx.ok('framing', q) if has else ctx.fail('framing', q, 'Identify the results as the institute’s own case study.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

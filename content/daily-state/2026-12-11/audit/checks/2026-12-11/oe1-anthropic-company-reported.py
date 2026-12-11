import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe1-anthropic-company-reported', 'artifact': 'episode', 'type': 'objection', 'story': 'Anthropic risk update', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported risk assessment; not independent replication')
    return ctx.ok('framing', q) if ctx.art_has(r'company-reported (?:risk assessment|update)|company.s own assessment of unreleased systems|Anthropic.s own (?:risk )?assessment') else ctx.fail('framing', q, 'Identify the Anthropic risk update as the company’s own assessment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

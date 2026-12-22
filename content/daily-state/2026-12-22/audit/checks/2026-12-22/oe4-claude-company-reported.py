import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe4-claude-company-reported', 'artifact': 'episode', 'type': 'objection', 'story': 'Claude release', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported model release, benchmark tables, pricing, and safeguard disclosures')
    p = r'(?:Anthropic (?:reports|reported|says)|Anthropic[- ]reported|Anthropic.s (?:own|internal) (?:tests|benchmarks)).{0,150}(?:57\.6|fifty-seven point six|FrontierCode|dishonesty)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Label the FrontierCode and behavioral-audit results as Anthropic-reported.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

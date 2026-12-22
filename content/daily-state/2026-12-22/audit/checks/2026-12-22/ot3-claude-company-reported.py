import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot3-claude-company-reported', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Anthropic Claude', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported model release, benchmark tables, pricing, and safeguard disclosures')
    p = r'(?:Anthropic.{0,120}reporting|Anthropic (?:reports|reported)|Anthropic[- ]reported|company[- ]reported).{0,150}(?:57\.6|FrontierCode|dishonesty)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Attribute the benchmark and audit results to Anthropic.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot1-crashtral-company-reported', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Crashtral', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Official Mistral AI blog post and technical summary')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:truck crash|Crashtral)[^.?!]{0,140}(?:in company tests|company[- ]reported|Mistral.s (?:tests|evaluations))|Mistral reports[^.?!]{0,120}(?:truck|crash)') else ctx.fail('framing', q, 'Attribute Crashtral performance to Mistral or its company tests.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

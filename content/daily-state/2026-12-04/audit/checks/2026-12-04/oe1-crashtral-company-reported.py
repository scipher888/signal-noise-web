import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe1-crashtral-company-reported', 'artifact': 'episode', 'type': 'objection', 'story': 'Crashtral', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Official Mistral AI blog post and technical summary')
    return ctx.ok('framing', q) if ctx.art_has(r'company[- ]reported|(?:Mistral (?:reports|says)|in Mistral.s (?:tests|evaluations))[^.!?]{0,180}(?:Crashtral|crash|error|displacement)|Mistral reports fourteen percent') else ctx.fail('framing', q, 'Identify the Crashtral evidence as company-reported.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

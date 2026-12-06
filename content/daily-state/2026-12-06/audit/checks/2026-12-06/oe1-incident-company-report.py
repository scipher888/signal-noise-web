import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe1-incident-company-report', 'artifact': 'episode', 'type': 'objection', 'story': 'Agent security', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'TechCrunch reporting citing Perplexity.*incident and benchmark claims not independently replicated here')
    if not ctx.art_has(r'(?is)Perplexity.{0,500}\b(?:reported|said|claimed)\b|\bcompany[- ]reported\b'):
        return ctx.fail('framing', q, 'Attribute the incident to the company rather than presenting it as independently established.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)

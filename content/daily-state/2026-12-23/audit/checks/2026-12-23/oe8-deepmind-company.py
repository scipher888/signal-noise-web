import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe8-deepmind-company', 'artifact': 'episode', 'type': 'objection', 'story': 'DeepMind oversight agent', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported early assessment citing Gray Swan AI testing')
    return ctx.ok('framing', q) if ctx.art_has(r'early company self.assessment|DeepMind (?:shared|reported|published) an early assessment') else ctx.fail('framing', q, 'Identify the numbers as early company-reported findings.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe2-medical-company-report', 'artifact': 'episode', 'type': 'objection', 'story': 'DeepMind medical preprint', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Author/company-reported preprint with partner case studies')
    return ctx.ok('framing', q) if ctx.art_has(r'DeepMind (?:reports|reported|says)|(?:company|author)[- ]reported preprint') else ctx.fail('framing', q, 'Attribute the findings to the study authors or company.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

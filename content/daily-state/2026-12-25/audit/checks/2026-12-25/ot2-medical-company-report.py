import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot2-medical-company-report', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Gemini medical benchmarks', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Author/company-reported preprint with partner case studies')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Google )?DeepMind preprint reports|DeepMind (?:reports|reported)|(?:company|author)[- ]reported preprint') else ctx.fail('framing', q, 'Attribute the findings to DeepMind or the study authors.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

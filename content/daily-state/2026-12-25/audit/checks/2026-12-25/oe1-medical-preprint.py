import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe1-medical-preprint', 'artifact': 'episode', 'type': 'objection', 'story': 'DeepMind medical preprint', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Author/company-reported preprint with partner case studies')
    return ctx.ok('framing', q) if ctx.art_has(r'\bpreprint\b|not peer[- ]reviewed') else ctx.fail('framing', q, 'Identify the medical study as a preprint.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

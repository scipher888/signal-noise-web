import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe9-flung-preprint', 'artifact': 'episode', 'type': 'objection', 'story': 'FLUNG 8B', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-authored arXiv preprint accompanying the FLUNG 8B release')
    p = r'\b(?:FLUNG|Black Forest Labs|BFL)\b[^.!?]{0,120}\bpreprint\b|\bpreprint\b[^.!?]{0,120}\b(?:FLUNG|Black Forest Labs|BFL)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Identify the FLUNG paper as a company-authored preprint.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

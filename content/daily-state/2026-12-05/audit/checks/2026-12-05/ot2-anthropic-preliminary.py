import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot2-anthropic-preliminary', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Anthropic model scaling', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'alignment comparisons preliminary and circumstantial')
    p = r'\b(?:alignment|misalignment|audits?)\b[\s\S]{0,180}\b(?:preliminary|circumstantial|suggestive|not conclusive)\b|\b(?:preliminary|circumstantial|suggestive|not conclusive)\b[^.!?]{0,120}\b(?:alignment|misalignment|audits?)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Qualify the alignment comparison as preliminary.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

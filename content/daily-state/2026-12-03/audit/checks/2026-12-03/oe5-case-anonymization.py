import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe5-case-anonymization', 'artifact': 'episode', 'type': 'objection', 'story': 'Audit case study', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'anonymized real-world stack audit case study')
    if not q:
        return ctx.need('framing', None, 'Case-study anonymization not found in framing.')
    p = r'anonymi[sz]ed\s+(?:(?:real[- ]world|software|stack)\s+)*(?:team|case study|audit|stack|app)|(?:team|case study|audit|stack)\s+(?:was|is)\s+anonymi[sz]ed'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Identify the case study as anonymized.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot2-metr-preliminary', 'artifact': 'takeaways', 'type': 'objection', 'story': 'METR case studies', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Preliminary research note by METR')
    return ctx.ok('framing', q) if ctx.art_has(r'\bpreliminary\b') else ctx.fail('framing', q, 'Call the METR work preliminary.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

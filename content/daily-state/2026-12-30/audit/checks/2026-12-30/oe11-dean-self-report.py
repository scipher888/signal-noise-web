import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe11-dean-self-report', 'artifact': 'episode', 'type': 'objection', 'story': 'Discovery Loop', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Author-published personal biography and portfolio page')
    p = r'\b(?:his site|Dean.s (?:personal )?(?:site|homepage|biography))\b[^.!?\n]{0,120}\b(?:details|says|lists|reports|describes)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Identify Dean’s personal site as the source of the biography or startup figures.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

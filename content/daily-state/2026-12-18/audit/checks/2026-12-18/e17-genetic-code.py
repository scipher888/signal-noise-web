import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-genetic-code', 'artifact': 'episode', 'type': 'comparison', 'story': 'Claude Conjectures', 'quote': 'genetic codes read in eight or sixteen letters instead of three'}


def check(ctx):
    q = ctx.find('claude', r'Claude may have found more:.*codes that are read four, eight, or even 16 letters at a time, a notable departure from the standard three')
    if not q:
        return ctx.need('claude', None, 'Need the specific comparison and its uncertain status.')
    return ctx.ok('claude', q) if ctx.art_has(r'(?i)\b(?:conjectures?|candidates?|unconfirmed|hypotheses)\b[^.!?]{0,180}genetic codes read in eight or sixteen letters') else ctx.fail('claude', q, 'The comparison must be framed as conjectural.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe4-truss-author-reported', 'artifact': 'episode', 'type': 'objection', 'story': 'Truss', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'design claims and compiler verification model are author-reported')
    if not ctx.art_has(r'\b(?:according to (?:Taylor|(?:the |Truss.s |Taylor.s )?README)|Taylor (?:says|reports|describes|claims) [^.!?]{0,100}\b(?:proof|compiler|verif\w*|contract)\w*|(?:author[ -](?:reported|published)|(?:the |Truss.s |Taylor.s )?README (?:says|reports|describes)))\b'):
        return ctx.fail('framing', q, 'Attribute the design and verification claims to Taylor or his project documentation.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot3-truss-prototype', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Truss', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Author-published open-source prototype README and repository')
    if not ctx.art_has(r'\b(?:Truss[^.!?]{0,80}\bprototype|prototype[^.!?]{0,80}\bTruss|Taylor.s (?:early |open-source )?prototype)\b'):
        return ctx.fail('framing', q, 'Identify Truss as a prototype.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)

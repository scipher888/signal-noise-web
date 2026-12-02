import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot3-pocketrl-preprint-status', 'artifact': 'takeaways', 'type': 'objection', 'story': 'PocketRL', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Author-reported arXiv preprint')
    if not ctx.art_has(r'\barXiv preprint\b|\bPocketRL\b[^.!?]{0,100}\b(?:preprint|not (?:yet )?peer[- ]reviewed)\b'):
        return ctx.fail('framing', q, 'Identify the PocketRL evidence as a preprint or explicitly state that it is not peer reviewed.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)

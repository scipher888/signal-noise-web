import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe8-peer-review', 'artifact': 'episode', 'type': 'objection', 'story': 'BSD preprint', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'neither human mathematical peer review nor full Clay-level verification is established')
    if not ctx.art_has(r'no (?:independent |human )?peer review has verified|not (?:yet )?peer[- ]reviewed|peer review (?:has not been|is not) established'):
        return ctx.fail('framing', q, 'A preprint label alone does not state that independent mathematical peer review has not verified it.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)

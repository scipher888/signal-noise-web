import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe9-navon-causation-unverified', 'artifact': 'episode', 'type': 'objection', 'story': 'Claude constitution', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'without confirming the viral line-removal claim')
    p = r'(?:unverified|unconfirmed|unclear|unknown|not publicly known|no evidence)[^.!?\n]{0,115}(?:Navon|objection|remov|wording)|(?:Navon|objection|critique)[^.!?\n]{0,115}(?:did not confirm|not established|unproven|has not said whether|overreaches)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Separate the documented critique from the unverified claim that it caused the wording change.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

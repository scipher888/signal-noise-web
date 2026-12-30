import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe2-weights-unconfirmed', 'artifact': 'episode', 'type': 'objection', 'story': 'DeepMind intrusion', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'does not state weights were confirmed safe or stolen')
    p = r'\b(?:unconfirmed|unclear|unknown|did not (?:say|confirm)|has not (?:said|confirmed)|no confirmation)\b[^.!?\n]{0,100}\bweights\b|\bweights\b[^.!?\n]{0,100}\b(?:unconfirmed|unclear|unknown|not confirmed)\b'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Explicitly distinguish reported code copies from unresolved weight theft.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe2-ajax-not-replicated', 'artifact': 'episode', 'type': 'objection', 'story': 'Ajax and Odysseus', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Author-reported benchmark breakdown; not independently replicated')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Ajax|GAIA|benchmarks?).{0,140}(?:not independently (?:replicated|verified)|need(?:s)? outside verification|await(?:s)? independent replication)') else ctx.fail('framing', q, 'State that the Ajax benchmarks lack independent replication.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

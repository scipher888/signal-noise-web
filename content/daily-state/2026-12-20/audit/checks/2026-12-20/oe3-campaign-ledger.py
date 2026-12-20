import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe3-campaign-ledger', 'artifact': 'episode', 'type': 'objection', 'story': 'Claude boycott', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Advocacy campaign site; its self-reported cancellation ledger cannot independently verify identity, billing, or cancellations')
    if not all(ctx.art_has(r) for r in (r'(?:cancellation|advocacy) campaign|campaign called Dump Claude', r'self[- ]report(?:ed|s)', r'(?:can.t|cannot|can not|unable to) (?:independently )?verify[^.!?]*identity[^.!?]*billing[^.!?]*cancellations?')):
        return ctx.fail('framing', q, 'Identify the advocacy campaign and its self-reported ledger’s limits on verifying identity, billing, and cancellation.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)

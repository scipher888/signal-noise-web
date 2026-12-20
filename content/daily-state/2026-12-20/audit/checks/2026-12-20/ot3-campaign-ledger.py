import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot3-campaign-ledger', 'artifact': 'takeaways', 'type': 'objection', 'story': 'MITNC license', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Advocacy campaign site; its self-reported cancellation ledger cannot independently verify identity, billing, or cancellations')
    if not all(ctx.art_has(r) for r in (r'(?:cancellation|advocacy) campaign|campaign called Dump Claude|Dump Claude campaign', r'self[- ]report(?:ed|s)', r'(?:can.t|cannot|can not|unable to) (?:independently )?verify[^.!?]*identity[^.!?]*billing[^.!?]*cancellations?')):
        return ctx.fail('framing', q, 'The self-reported label does not replace the advocacy attribution and explicit verification limits.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)

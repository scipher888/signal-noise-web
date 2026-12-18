import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe8-epoch-prior-verdict', 'artifact': 'episode', 'type': 'objection', 'story': 'Benchmark audit', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'already marked Vending-Bench 2 .Flawed. on Oct 21, 2026')
    return ctx.ok('framing', q) if ctx.art_has(r'(?is)(?:Epoch AI[^.!?]{0,180})?(?:already|previously|October 21|Oct\.? 21)[^!?]{0,140}Vending[- ]Bench 2|Vending[- ]Bench 2[^!?]{0,120}(?:already|previously|October 21|Oct\.? 21)[^!?]{0,100}') else ctx.fail('framing', q, 'Make clear that Epoch had already rated Vending-Bench 2 flawed; that rating does not verify the alleged Astra run.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

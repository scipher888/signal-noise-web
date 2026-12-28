import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe7-riemann-preprint', 'artifact': 'episode', 'type': 'objection', 'story': 'Riemann eight K and Qwen', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'arXiv preprint \(arXiv:2612\.32252\)')
    if not ctx.art_has(r'\bpreprint\b|not (?:yet )?peer.reviewed|has not (?:yet )?been peer.reviewed'):
        return ctx.fail('framing', q, 'Carry the preprint qualifier.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)

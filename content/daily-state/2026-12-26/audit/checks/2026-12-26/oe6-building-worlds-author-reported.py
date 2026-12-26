import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe6-building-worlds-author-reported', 'artifact': 'episode', 'type': 'objection', 'story': 'Multi-agent drift', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Author-reported experimental multi-agent simulations and literature synthesis')
    if not q:
        return ctx.need('framing', None, 'Find Building Worlds framing.')
    return ctx.ok('framing', q) if ctx.art_has(r'Krishnan.{0,85}(?:reports|reported|his (?:own )?simulations)|Building Worlds.{0,85}(?:author[- ]reported|self[- ]reported)|(?:author[- ]reported|self[- ]reported).{0,85}(?:Krishnan|Building Worlds)') else ctx.fail('framing', q, 'Label Building Worlds findings as author-reported.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

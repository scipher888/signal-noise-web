import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe3-early-adopter-selection', 'artifact': 'episode', 'type': 'objection', 'story': 'MIT–Anthropic trial', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'248 non-randomized early adopters')
    if not ctx.art_has(r'(?is)early adopters.{0,100}(?:sought out coding agents on their own|self-selected|were not randomized|adopted voluntarily)|(?:self-selected|non[- ]randomized) early adopters'):
        return ctx.fail('framing', q, 'Distinguish self-selected early adopters from the randomized groups.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)

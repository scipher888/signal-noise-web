import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe7-korpman-author-reported', 'artifact': 'episode', 'type': 'objection', 'story': 'Multi-agent drift', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Independent researcher empirical study.*author-reported')
    if not q:
        return ctx.need('framing', None, 'Find Korpman study framing.')
    return ctx.ok('framing', q) if ctx.art_has(r'Korpman.{0,85}(?:reports|reported|his own study)|(?:author[- ]reported|self[- ]reported).{0,85}(?:Korpman|LessWrong|attractor)') else ctx.fail('framing', q, 'Label the LessWrong results as author-reported.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

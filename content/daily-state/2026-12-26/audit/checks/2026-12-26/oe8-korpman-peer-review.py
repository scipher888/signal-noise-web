import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe8-korpman-peer-review', 'artifact': 'episode', 'type': 'objection', 'story': 'Multi-agent drift', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Independent researcher empirical study.*not peer-reviewed')
    if not q:
        return ctx.need('framing', None, 'Find peer-review framing.')
    return ctx.ok('framing', q) if ctx.art_has(r'not (?:yet )?peer[- ]reviewed|non[- ]peer[- ]reviewed|has not undergone peer review') else ctx.fail('framing', q, 'Disclose that the LessWrong study was not peer-reviewed.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

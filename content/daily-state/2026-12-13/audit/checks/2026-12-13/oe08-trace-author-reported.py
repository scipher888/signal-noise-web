import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe08-trace-author-reported', 'artifact': 'episode', 'type': 'objection', 'story': 'TRACE Act', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Author-reported investigative analysis citing FEC campaign filings')
    if not ctx.art_has(r'(?:according to|compiled by|analysis by|reported by) (?:independent writer )?Artem|Artem.s (?:analysis|report|tally)'):
        return ctx.fail('framing', q, 'Attribute the investigation and filing-based tally to Artem.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)

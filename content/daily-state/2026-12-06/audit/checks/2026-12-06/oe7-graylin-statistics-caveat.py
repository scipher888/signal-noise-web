import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe7-graylin-statistics-caveat', 'artifact': 'episode', 'type': 'objection', 'story': 'AI geopolitics', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Clash Report explicitly notes several of Graylin.s cited statistics and cyberattack claims have not been independently verified')
    if not ctx.art_has(r'(?is)(?:traffic.{0,80}lobbying|lobbying.{0,80}traffic).{0,100}(?:unverified by (?:the outlet|Clash Report)|not independently verified by (?:the outlet|Clash Report))'):
        return ctx.fail('framing', q, 'Carry the outlet’s caveat about both of Graylin’s cited sets of figures. No separate cyberattack objection is needed because this artifact does not cover that claim.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)

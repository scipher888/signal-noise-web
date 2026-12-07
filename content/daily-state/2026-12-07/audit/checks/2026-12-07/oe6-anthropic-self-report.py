import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe6-anthropic-self-report', 'artifact': 'episode', 'type': 'objection', 'story': 'Frontier AI regulation', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'self-reported company commitments, not independent audit')
    return ctx.ok('framing', q) if ctx.art_has(r'(?i)company statement|self[- ]reported|not independently (?:audited|verified)|first[- ]party account') else ctx.fail('framing', q, 'Identify the account as Anthropic’s own, not an independent audit.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

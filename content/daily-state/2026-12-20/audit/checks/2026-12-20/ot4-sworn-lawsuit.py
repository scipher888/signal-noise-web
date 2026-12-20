import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot4-sworn-lawsuit', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Court filings', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'News report on sworn declarations in a four-state attorneys general lawsuit')
    if not all(ctx.art_has(r) for r in (r'\bNPR\b', r'sworn (?:declarations|court filings)', r'(?:four|4)[- ]state attorneys general lawsuit|lawsuit[^.!?]*\b(?:four|4) state attorneys general')):
        return ctx.fail('framing', q, 'Carry the sworn-declaration and four-state lawsuit context alongside NPR attribution.')
    return ctx.ok('framing', q)


if __name__ == '__main__':
    run_cli(CLAIM, check)

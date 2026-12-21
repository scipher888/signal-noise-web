import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe7-not-audited-revenue', 'artifact': 'episode', 'type': 'objection', 'story': 'AI household spending', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'rather than audited lab revenue')
    return ctx.ok('framing', q) if ctx.art_has(r'(?is)(?:not|rather than|as opposed to).{0,30}(?:audited|official|company-reported).{0,25}(?:revenue|sales)|(?:cannot|can.t|should not).{0,30}(?:infer|treat).{0,40}(?:lab|company) revenue') else ctx.fail('framing', q, 'Distinguish sampled payments from audited lab revenue.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

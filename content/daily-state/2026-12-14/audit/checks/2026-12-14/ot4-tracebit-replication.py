import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot4-tracebit-replication', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Tracebit video game test', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'no independent third-party replication')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Tracebit|game lures|game tests)[^.]{0,250}(?:no independent (?:third.party )?replication|not independently replicated)|(?:no independent (?:third.party )?replication|not independently replicated)[^.]{0,160}(?:Tracebit|game lures|game tests)') else ctx.fail('framing', q, 'State that the Tracebit test lacks independent replication.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

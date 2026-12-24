import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe8-eim-no-log-audit', 'artifact': 'episode', 'type': 'objection', 'story': 'EIM-1 retrospective', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'no independent audit of raw logs')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:no|without) (?:an? )?independent (?:audit|review) of (?:the )?(?:raw |underlying )?logs|(?:raw |underlying )?logs (?:were |have )?not (?:been )?independently (?:audited|reviewed)') else ctx.fail('framing', q, 'Disclose that the raw logs were not independently audited.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

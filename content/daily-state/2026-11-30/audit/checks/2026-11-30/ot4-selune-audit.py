import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot4-selune-audit', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Selune', 'quote': None}


def check(ctx):
    s = ctx.find('framing', r'creator-reported and not independently audited')
    p = r'(?is)(?:Sel[uû]ne|Dreamscape|retrieval|microseconds?).{0,180}(?:not independently (?:audited|verified)|no independent (?:audit|verification)|unaudited)'
    return ctx.ok('framing', s) if ctx.art_has(p) else ctx.fail('framing', s, 'Disclose the lack of independent audit for the reported measurement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe3-ada-no-replication', 'artifact': 'episode', 'type': 'objection', 'story': 'GPT-Ada showcase', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Company-reported product and research preview; no independent replication')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:no|without|lacks?) independent (?:replication|reproduction|testing|validation)|not independently (?:tested|replicated|validated)|until independent teams can test GPT[-‑]Ada') else ctx.fail('framing', q, 'Disclose the absence of independent replication or testing.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

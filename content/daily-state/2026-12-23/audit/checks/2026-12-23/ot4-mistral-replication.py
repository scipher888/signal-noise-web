import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot4-mistral-replication', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Mistral Discovery', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'independent replication of Mistral 5 Flash and Nano scores not yet established')
    return ctx.ok('framing', q) if ctx.art_has(r'no independent replication|independent replication[^.!?]{0,80}not (?:yet )?established|not (?:yet )?independently (?:replicated|verified)') else ctx.fail('framing', q, 'State that the company benchmark results have not been independently replicated.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

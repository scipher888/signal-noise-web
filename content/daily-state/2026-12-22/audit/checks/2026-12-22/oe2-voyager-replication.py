import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe2-voyager-replication', 'artifact': 'episode', 'type': 'objection', 'story': 'Voyager', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'internal/partner benchmark claims; not independent replication')
    p = r'(?:Voyager|GPT-Ada|OpenAI.{0,35}benchmark).{0,160}(?:not independently replicated|no independent replication|not an independent replication)|(?:not independently replicated|no independent replication).{0,120}(?:Voyager|GPT-Ada)'
    return ctx.ok('framing', q) if ctx.art_has(p) else ctx.fail('framing', q, 'Distinguish OpenAI’s benchmark results from independent replication.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

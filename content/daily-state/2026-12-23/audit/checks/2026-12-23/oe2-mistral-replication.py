import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe2-mistral-replication', 'artifact': 'episode', 'type': 'objection', 'story': 'Mistral Discovery', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'independent replication of Mistral 5 Flash and Nano scores not yet established')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Mistral|Flash|Nano|scores|benchmarks)[^.!?]{0,140}(?:no independent replication|independent(?:ly)? (?:replication|replicated|verified)[^.!?]{0,40}(?:not|unestablished)|not (?:yet )?independently (?:replicated|verified))') else ctx.fail('framing', q, 'State that independent replication of the Mistral benchmark results is not established.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

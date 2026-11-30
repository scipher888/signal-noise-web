import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe1-qwen-vendor', 'artifact': 'episode', 'type': 'objection', 'story': 'Qwen Audio', 'quote': None}


def check(ctx):
    s = ctx.find('framing', r'latency and barge-in quality are company-reported')
    p = r'(?:company|vendor)[- ]reported|(?:Alibaba|Qwen(?:Cloud)?)(?:.s (?:team|docs))? (?:reports?|claims?|says?|describes?)\b'
    return ctx.ok('framing', s) if ctx.art_has(p) else ctx.fail('framing', s, 'Attribute voice performance claims to the vendor.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot3-selune-creator', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Selune', 'quote': None}


def check(ctx):
    s = ctx.find('framing', r'retrieval latency numbers.*creator-reported')
    p = r'(?is)(?:self|creator|author)[- ]reported.{0,80}(?:microseconds?|retrieval|µs)|(?:retrieval|microseconds?).{0,60}(?:self|creator)[- ]reported'
    return ctx.ok('framing', s) if ctx.art_has(p) else ctx.fail('framing', s, 'Attribute retrieval performance to the creator.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

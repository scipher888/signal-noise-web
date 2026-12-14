import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'oe1-tracebit-vendor', 'artifact': 'episode', 'type': 'objection', 'story': 'Tracebit game traps', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Security vendor research experiment')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Tracebit|security vendor).{0,100}(?:experiment|test|reported|research)|vendor.reported') else ctx.fail('framing', q, 'Identify the findings as coming from the vendor’s experiment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

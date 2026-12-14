import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'ot3-tracebit-vendor', 'artifact': 'takeaways', 'type': 'objection', 'story': 'Tracebit video game test', 'quote': None}


def check(ctx):
    q = ctx.find('framing', r'Security vendor research experiment')
    return ctx.ok('framing', q) if ctx.art_has(r'(?:Tracebit|security vendor).{0,100}(?:test|experiment|reported|research)|vendor.reported') else ctx.fail('framing', q, 'Identify the quantitative findings as coming from Tracebit’s test.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

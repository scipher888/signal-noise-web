import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e75-requesty-date', 'artifact': 'episode', 'type': 'attribution', 'story': 'Requesty benchmark', 'quote': 'AI gateway Requesty published an internal Go backend benchmark yesterday'}


def check(ctx):
    q = ctx.find('deepseek', r'BYThibault JaiguDATEDec 16, 2026')
    g = ctx.find('deepseek', r'Requesty Coding Benchmark has 129 tasks taken from real changes to our own Go backend')
    a = ctx.find('requestyai', r'Vendor-published internal benchmark from AI gateway Requesty')
    return ctx.ok('deepseek', q, g + ' ' + a + ' Relative to the stated December 17 episode date.') if q and g and a else ctx.need('deepseek', q, 'Check publisher, method and date.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

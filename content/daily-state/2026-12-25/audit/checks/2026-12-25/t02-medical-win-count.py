import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't02-medical-win-count', 'artifact': 'takeaways', 'type': 'number', 'story': 'Gemini medical benchmarks', 'quote': 'Gemini 4 led 10 of 12 medical benchmarks'}


def check(ctx):
    q = ctx.find('gemini42', r'Gemini 4 formed the full empirical cost-accuracy frontier and led 10 of 12 benchmarks at peak effort')
    if not q:
        return ctx.need('gemini42', None, 'Need the count and effort setting.')
    return ctx.ok('gemini42', q) if ctx.art_has(r'(?:peak effort[^.!?]{0,100}10 of 12|10 of 12[^.!?]{0,100}peak effort)') else ctx.fail('gemini42', q, 'The takeaway omits the peak-effort qualifier.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

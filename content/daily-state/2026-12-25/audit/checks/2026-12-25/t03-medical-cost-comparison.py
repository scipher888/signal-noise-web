import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't03-medical-cost-comparison', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Gemini medical benchmarks', 'quote': 'Gemini 4 led 10 of 12 medical benchmarks at lower API cost than Claude Opus 5.5'}


def check(ctx):
    q = ctx.find('gemini42', r'Neon achieved the highest overall average at 2\.6-fold lower estimated API cost than Opus 5\.5')
    return ctx.fail('gemini42', q, 'The reported cost is an estimated aggregate for specific variants; it is not a cost comparison attached to the family’s ten wins.') if q else ctx.need('gemini42', None, 'Need the scope of the cost estimate.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

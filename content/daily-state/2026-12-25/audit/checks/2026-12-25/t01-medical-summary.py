import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't01-medical-summary', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Gemini medical benchmarks', 'quote': 'A Google DeepMind preprint reports Gemini 4 led 10 of 12 medical benchmarks at lower API cost than Claude Opus 5.5, though the overall 12-suite margin was not statistically significant, administrative task completion reached 23.3 percent, and partner audits flagged factual slips'}


def check(ctx):
    q = ctx.find('gemini4', r'At peak effort, the Gemini 4 family led 10 of 12 benchmarks, as Gemini 4 Neon topped seven, Gemini 4 Carbon two, and Gemini 4 Helium one')
    return ctx.fail('gemini4', q, 'The summary conflates peak-effort family wins with model-specific estimated cost and statistical comparisons; 23.3% also applies to strict pass@1 on one benchmark.') if q else ctx.need('gemini4', None, 'Check model, effort, and administrative benchmark scope.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e31-ai-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR review', 'quote': "METR estimated around eighty percent of October's speedup came from AI assisting researchers"}


def check(ctx):
    q = ctx.find('metr', r'We guess that a majority \(perhaps ≈80%\) of the current \(October 2026\) acceleration is due to AI')
    if q:
        return ctx.fail('metr', q, 'The highly uncertain estimate concerns the share of capabilities acceleration due to AI overall, not the share of speedup specifically due to researcher assistance.')
    return ctx.need('metr', None, 'Check the causal category and denominator.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

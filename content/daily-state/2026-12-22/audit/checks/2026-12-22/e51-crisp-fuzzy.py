import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e51-crisp-fuzzy', 'artifact': 'episode', 'type': 'comparison', 'story': 'Research telemetry', 'quote': 'In a broader October dataset, clearly defined tasks reached seventy-eight percent automation versus fourteen percent for fuzzy goals'}


def check(ctx):
    q = ctx.find('anthropic222', r'In October, 78% of the crispest quintile of work and 14% of the fuzziest were at AL4 or above')
    if q:
        return ctx.fail('anthropic222', q, 'These are shares at AL4 or above for the two extreme workstream quintiles, not generic automation percentages for all clear and fuzzy tasks.')
    return ctx.need('anthropic222', None, 'Verify the cohorts and automation threshold.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

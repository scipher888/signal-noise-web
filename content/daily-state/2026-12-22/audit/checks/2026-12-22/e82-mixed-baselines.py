import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e82-mixed-baselines', 'artifact': 'episode', 'type': 'number', 'story': 'Research telemetry', 'quote': 'researcher agent spend rises one hundred times and code output jumps one hundred fifty times in a single year'}


def check(ctx):
    q = ctx.find('anthropic222', r'lines of code changed per contributor reached about 150 times the Anthropic average between 2021 and 2024')
    if q:
        return ctx.fail('anthropic222', q, 'The code figure compares November with a multi-year baseline per contributor, not a one-year increase in total output; the spend figure is an approximate median.')
    return ctx.need('anthropic222', None, 'Verify both denominators and time windows.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

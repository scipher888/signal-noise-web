import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e50-code-output', 'artifact': 'episode', 'type': 'comparison', 'story': 'Research telemetry', 'quote': 'code output hit one hundred fifty times the 2021-to-2024 average'}


def check(ctx):
    q = ctx.find('anthropic222', r'lines of code changed per contributor reached about 150 times the Anthropic average between 2021 and 2024')
    if q:
        return ctx.fail('anthropic222', q, 'The figure is approximate and normalized per contributor; it is not total code output.')
    return ctx.need('anthropic222', None, 'Verify the unit and baseline.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e48-spend-percentile', 'artifact': 'episode', 'type': 'comparison', 'story': 'Research telemetry', 'quote': 'top users spending eleven times the median'}


def check(ctx):
    q = ctx.find('anthropic222', r'a researcher at the 90th percentile now spends 11 times as much as the median')
    if q:
        return ctx.fail('anthropic222', q, 'The figure is for the 90th percentile, not the highest spenders or the average of a top-user group.')
    return ctx.need('anthropic222', None, 'Verify which percentile or group the figure describes.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

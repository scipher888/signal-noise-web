import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e44-nearly-ninefold', 'artifact': 'episode', 'type': 'comparison', 'story': 'Heavy workloads', 'quote': 'pulls the mean up nearly ninefold'}


def check(ctx):
    mean = ctx.find('openai', r'Average: 2\.9 watt-hours')
    median = ctx.find('openai', r'Median: 0\.33 watt-hours')
    cause = ctx.find('openai', r'The median and average electricity numbers are far apart because a small share of long, demanding jobs')
    if not (mean and median and cause):
        return ctx.need('openai', mean, 'Need both electricity figures and the reported explanation.')
    return ctx.ok('openai', mean, '2.9 / 0.33 is about 8.79, relative to the median, not a counterfactual mean. Median source: ' + median + ' Explanation: ' + cause)


if __name__ == '__main__':
    run_cli(CLAIM, check)

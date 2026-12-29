import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e68-compute-incentive', 'artifact': 'episode', 'type': 'attribution', 'story': 'Nvidia rumor', 'quote': "arguing free weights fuel Nvidia's compute flywheel by forcing rivals to buy chips"}


def check(ctx):
    q = ctx.find('kcapitalx', r'OpenAI and Anthropic face increasing competitive pressure, incentivizing them to buy more compute')
    return ctx.fail('kcapitalx', q, 'The post describes an incentive to buy compute, not compulsion to buy chips.') if q else ctx.need('kcapitalx', None, 'Need the author’s wording on rival purchases.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

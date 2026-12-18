import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't06-only-four', 'artifact': 'takeaways', 'type': 'number', 'story': 'Anthropic conjecture catalog', 'quote': 'only four have early in-house lab checks'}


def check(ctx):
    q = ctx.find('claude', r'We have preliminary evidence supporting four of them')
    return ctx.fail('claude', q, 'Four is the count with reported preliminary support, not an exhaustive count of candidates tested.') if q else ctx.need('claude', None, 'Need an explicit count of all in-house tests.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

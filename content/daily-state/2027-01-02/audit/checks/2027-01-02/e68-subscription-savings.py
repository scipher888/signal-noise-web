import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e68-subscription-savings', 'artifact': 'episode', 'type': 'comparison', 'story': 'Willison review', 'quote': 'two-hundred-dollar monthly individual subscriptions beat tens of thousands in API fees'}


def check(ctx):
    return ctx.require('simonw', r'paying \$200 a month to OpenAI and \$200 a month to Anthropic', r'would have racked up at least \$25,000 in API charges over the course of 2026', r'These subscription deals are only for individuals', note='Willison’s hypothetical API cost for his own usage, not a general savings guarantee.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

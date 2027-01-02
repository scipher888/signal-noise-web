import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e69-monthly-price', 'artifact': 'episode', 'type': 'number', 'story': 'Willison review', 'quote': 'two-hundred-dollar monthly individual subscriptions'}


def check(ctx):
    return ctx.require('simonw', r'paying \$200 a month to OpenAI and \$200 a month to Anthropic', r'These subscription deals are only for individuals')


if __name__ == '__main__':
    run_cli(CLAIM, check)

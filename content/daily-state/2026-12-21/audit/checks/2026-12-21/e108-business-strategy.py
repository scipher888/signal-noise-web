import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e108-business-strategy', 'artifact': 'episode', 'type': 'opinion', 'story': 'AI household spending', 'quote': "ChatGPT's twenty-three-dollar steady mass model beats Grok's fifty-four-dollar luxury tier as a durable business strategy"}


def check(ctx):
    return ctx.need('a16z2', ctx.find('a16z2', r'ChatGPT has kept spend per payer steady all year'), 'Price and adoption data do not decide long-run strategy.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

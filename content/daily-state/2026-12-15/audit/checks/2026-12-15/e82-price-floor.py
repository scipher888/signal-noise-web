import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e82-price-floor', 'artifact': 'episode', 'type': 'qualifier', 'story': 'DeepSeek Flash', 'quote': 'pricing starts at'}


def check(ctx):
    return ctx.require('framing', r'OpenRouter.*(?:pricing starts? at|lowest provider price|prices from)', note='A live provider price is not necessarily a starting price.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

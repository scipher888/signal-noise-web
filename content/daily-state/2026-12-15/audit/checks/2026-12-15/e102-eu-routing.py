import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e102-eu-routing', 'artifact': 'episode', 'type': 'qualifier', 'story': 'DeepSeek Flash', 'quote': 'OpenRouter lacks EU in-region routing'}


def check(ctx):
    return ctx.require('framing', r'OpenRouter.*(?:no EU in-region routing|EU in-region routing (?:is )?unavailable)', note='The supplied marketplace framing does not describe routing.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

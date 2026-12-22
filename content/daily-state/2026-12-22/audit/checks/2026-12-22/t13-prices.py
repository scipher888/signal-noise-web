import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't13-prices', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Anthropic Claude', 'quote': 'at unchanged prices'}


def check(ctx):
    return ctx.require('anthropic', r'Both models are priced the same as their predecessors')


if __name__ == '__main__':
    run_cli(CLAIM, check)

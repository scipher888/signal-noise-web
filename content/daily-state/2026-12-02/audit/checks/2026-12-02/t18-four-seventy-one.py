import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't18-four-seventy-one', 'artifact': 'takeaways', 'type': 'number', 'story': 'PocketRL', 'quote': 'for 4.71 dollars'}


def check(ctx):
    return ctx.require('pocketrl', r'on a single RTX 5090 for just \$4\.71\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)

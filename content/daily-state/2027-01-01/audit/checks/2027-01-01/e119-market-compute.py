import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e119-market-compute', 'artifact': 'episode', 'type': 'number', 'story': 'River one', 'quote': 'roughly seven point five million dollars in market compute'}


def check(ctx):
    return ctx.require('river', r'~\$7\.5M all-in at an example \$5\.45/hr market rate', note='Estimated equivalent, not a disclosed invoice.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

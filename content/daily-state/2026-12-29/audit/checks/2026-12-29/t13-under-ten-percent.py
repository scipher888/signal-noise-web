import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't13-under-ten-percent', 'artifact': 'takeaways', 'type': 'number', 'story': 'Umber Finch fraud test', 'quote': 'under ten percent'}


def check(ctx):
    return ctx.require('anthropic', r'reached fewer than 10% of Free, Pro, Max,? and Ultra accounts using the app')


if __name__ == '__main__':
    run_cli(CLAIM, check)

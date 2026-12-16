import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e55-hours-estimate', 'artifact': 'episode', 'type': 'number', 'story': 'Agent scaling', 'quote': 'the three point eight hour figure'}


def check(ctx):
    return ctx.require('anthropic', r'October, 3\.8 hours, 195× volume', r'Time the agents active in each month needed to match March’s volume of work')


if __name__ == '__main__':
    run_cli(CLAIM, check)

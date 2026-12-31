import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e82-ramp-date', 'artifact': 'episode', 'type': 'number', 'story': 'Ramp audit', 'quote': 'December twenty-first Ramp Economics Lab audit'}


def check(ctx):
    return ctx.require('ramp', r'Back to Ramp Economics Lab', r'December 21, 2026', r'We gave three models \$1,000 each to scan')


if __name__ == '__main__':
    run_cli(CLAIM, check)

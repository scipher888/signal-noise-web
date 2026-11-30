import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't11-bench-version', 'artifact': 'takeaways', 'type': 'number', 'story': 'Bottega', 'quote': 'Terminal-Bench 2.1'}


def check(ctx):
    return ctx.require('bottega', r'Terminal-Bench 2\.1, coding tasks')


if __name__ == '__main__':
    run_cli(CLAIM, check)

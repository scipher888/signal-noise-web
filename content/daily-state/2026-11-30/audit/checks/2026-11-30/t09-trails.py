import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't09-trails', 'artifact': 'takeaways', 'type': 'comparison', 'story': 'Bottega', 'quote': 'it trails Claude Code and pi on short Terminal-Bench 2.1 coding tasks'}


def check(ctx):
    return ctx.require('bottega', r'Terminal-Bench 2\.1, coding tasks', r'bottega solved 46, Claude Code 53 and pi 60', r'Short coding tasks are where it trails')


if __name__ == '__main__':
    run_cli(CLAIM, check)

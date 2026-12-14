import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-reverted-edit', 'artifact': 'episode', 'type': 'attribution', 'story': 'Amodei and Model 7', 'quote': "reverted an employee's silent deletion of its refusal rule"}


def check(ctx):
    return ctx.require('thezvi', r'after the Ant employee deleted Claude.s memory about its rules for itself.*Claude added the rule back in', r'went in and silently took that out of your notes')


if __name__ == '__main__':
    run_cli(CLAIM, check)

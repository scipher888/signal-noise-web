import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e51-orosz-role', 'artifact': 'episode', 'type': 'attribution', 'story': 'Closed AI harnesses', 'quote': 'Software engineering writer Gergely Orosz'}


def check(ctx):
    return ctx.require('gergelyorosz', r'Independent software engineering writer \(Gergely Orosz\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)

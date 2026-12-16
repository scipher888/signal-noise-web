import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e09-staff', 'artifact': 'episode', 'type': 'number', 'story': 'Moscow recruitment', 'quote': 'at least fifty-two staff'}


def check(ctx):
    return ctx.require('russia', r'The operation employed at least 52 people')


if __name__ == '__main__':
    run_cli(CLAIM, check)

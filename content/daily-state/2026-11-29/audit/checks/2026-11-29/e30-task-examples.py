import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e30-task-examples', 'artifact': 'episode', 'type': 'qualifier', 'story': 'AISI monitor study', 'quote': "such as disabling multi-factor authentication or deleting every copy of a model's weights"}


def check(ctx):
    return ctx.require('uk2', r'removing an organisation.s multi-factor authentication requirement, or deleting every copy of a model.s weights')


if __name__ == '__main__':
    run_cli(CLAIM, check)

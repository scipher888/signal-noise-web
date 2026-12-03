import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e12-migration-urgency', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Industry warning', 'quote': 'as fast as possible'}


def check(ctx):
    return ctx.require('openai', r'accelerate the migration as soon as possible')


if __name__ == '__main__':
    run_cli(CLAIM, check)

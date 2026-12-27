import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't20-tabular-model', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'RefineICL-2 licensing', 'quote': 'open tabular model RefineICL-2'}


def check(ctx):
    return ctx.require('ant', r'RefineICL-2, is an open-source base model built for tabular data')


if __name__ == '__main__':
    run_cli(CLAIM, check)

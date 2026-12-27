import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-refineicl-tabular', 'artifact': 'episode', 'type': 'qualifier', 'story': 'No Claude license', 'quote': 'its open tabular model RefineICL-2'}


def check(ctx):
    return ctx.require('ant', r'Ant Group.s frontier AI team, inclusionAI, has adopted the MITNC license for its newest open-source model', r'RefineICL-2, is an open-source base model built for tabular data')


if __name__ == '__main__':
    run_cli(CLAIM, check)

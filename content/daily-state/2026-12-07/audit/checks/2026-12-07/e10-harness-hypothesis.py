import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e10-harness-hypothesis', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Freehand', 'quote': 'tests whether mainstream coding harnesses have started holding top models back'}


def check(ctx):
    return ctx.require('freehand', r'For frontier models, the decisions a harness fixes in advance.*cost more than they save', r'Across all 11 settings, we compare Freehand against each model’s first-party harness')


if __name__ == '__main__':
    run_cli(CLAIM, check)

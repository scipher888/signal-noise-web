import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e03-harness-creators', 'artifact': 'episode', 'type': 'attribution', 'story': 'Freehand', 'quote': 'agent harnesses built by its own creators'}


def check(ctx):
    return ctx.require('freehand', r'harnesses built by the models’ own developers')


if __name__ == '__main__':
    run_cli(CLAIM, check)

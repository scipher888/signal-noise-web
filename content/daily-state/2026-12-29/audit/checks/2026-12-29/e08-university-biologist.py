import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e08-university-biologist', 'artifact': 'episode', 'type': 'attribution', 'story': 'Foldseek and Claude', 'quote': 'Seoul National University biologist Martin Steinegger'}


def check(ctx):
    return ctx.require('steinegger', r'Martin Steinegger, a computational biologist at Seoul National University')


if __name__ == '__main__':
    run_cli(CLAIM, check)

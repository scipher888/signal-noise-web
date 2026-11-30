import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e25-edges-pi', 'artifact': 'episode', 'type': 'comparison', 'story': 'Bottega benchmarks', 'quote': 'Bottega edged past the pi harness'}


def check(ctx):
    return ctx.require('bottega', r'against pi with a reply guard', r'Tasks passed', r'333 against 332\b', r'329 against 323\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)

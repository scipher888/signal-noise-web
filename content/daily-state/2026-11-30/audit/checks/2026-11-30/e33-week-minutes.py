import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e33-week-minutes', 'artifact': 'episode', 'type': 'number', 'story': 'Bottega benchmarks', 'quote': 'in two hundred forty-three minutes'}


def check(ctx):
    return ctx.require('bottega', r'one week \(89 tasks\)', r'\b243 minutes against 1,116\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)

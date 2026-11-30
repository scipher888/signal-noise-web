import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e32-week-passes', 'artifact': 'episode', 'type': 'number', 'story': 'Bottega benchmarks', 'quote': 'Bottega passed all eighty-nine'}


def check(ctx):
    return ctx.require('bottega', r'one week \(89 tasks\)', r'\b89 against 89\b', r'Tasks passed')


if __name__ == '__main__':
    run_cli(CLAIM, check)

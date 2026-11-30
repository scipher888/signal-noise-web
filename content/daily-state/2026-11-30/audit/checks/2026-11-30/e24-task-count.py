import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e24-task-count', 'artifact': 'episode', 'type': 'number', 'story': 'Bottega benchmarks', 'quote': 'three hundred thirty-eight tasks'}


def check(ctx):
    return ctx.require('bottega', r'scripted team work: 338 tasks over')


if __name__ == '__main__':
    run_cli(CLAIM, check)

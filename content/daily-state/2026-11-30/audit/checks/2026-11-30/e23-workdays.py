import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e23-workdays', 'artifact': 'episode', 'type': 'number', 'story': 'Bottega benchmarks', 'quote': 'twenty simulated workdays'}


def check(ctx):
    return ctx.require('bottega', r'scripted team work: 338 tasks over 20 working days')


if __name__ == '__main__':
    run_cli(CLAIM, check)

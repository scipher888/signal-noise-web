import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e38-short-tasks', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Bottega benchmarks', 'quote': "on Terminal-Bench 2.1's short coding tasks with DeepSeek V4.1 Flash"}


def check(ctx):
    return ctx.require('bottega', r'Terminal-Bench 2\.1, coding tasks with DeepSeek V4\.1 Flash', r'Short coding tasks are where it trails')


if __name__ == '__main__':
    run_cli(CLAIM, check)

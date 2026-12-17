import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e82-rank', 'artifact': 'episode', 'type': 'number', 'story': 'Requesty benchmark', 'quote': 'fourth among thirty-six models'}


def check(ctx):
    return ctx.require('deepseek', r'DeepSeek V4\.1 Flash 1214.*tied #4 of 36', note='Fourth is a tie, not sole fourth place.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

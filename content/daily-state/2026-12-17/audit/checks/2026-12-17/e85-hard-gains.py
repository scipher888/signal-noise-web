import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e85-hard-gains', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Requesty benchmark', 'quote': 'Gains centered on extra-hard and extreme tasks'}


def check(ctx):
    return ctx.require('deepseek', r'Against 1017 it gains 15 points overall, 37 points on xhard tasks and 28 points on xtreme tasks', r'1214 solves 22 tasks that 1017 cannot, 17 of them xhard or xtreme')


if __name__ == '__main__':
    run_cli(CLAIM, check)

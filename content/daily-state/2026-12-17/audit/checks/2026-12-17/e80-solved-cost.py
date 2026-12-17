import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e80-solved-cost', 'artifact': 'episode', 'type': 'number', 'story': 'Requesty benchmark', 'quote': 'thirteen cents per solved task'}


def check(ctx):
    return ctx.require('deepseek', r'Flash 1214 on our coding benchmark: tied #4 of 36 at \$0\.13 per solved task')


if __name__ == '__main__':
    run_cli(CLAIM, check)

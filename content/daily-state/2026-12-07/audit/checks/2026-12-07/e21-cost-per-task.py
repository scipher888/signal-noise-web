import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e21-cost-per-task', 'artifact': 'episode', 'type': 'comparison', 'story': 'Freehand', 'quote': 'forty-nine percent lower cost per task'}


def check(ctx):
    return ctx.require('freehand', r'outscores each model’s first-party harness in every setting, by 5\.1 points on average at 49% lower cost per task')


if __name__ == '__main__':
    run_cli(CLAIM, check)

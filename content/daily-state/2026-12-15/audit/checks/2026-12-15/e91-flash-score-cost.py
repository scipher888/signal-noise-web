import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e91-flash-score-cost', 'artifact': 'episode', 'type': 'number', 'story': 'DeepSeek Flash', 'quote': 'Flash 1214 scored forty-nine for three dollars and twenty-five cents'}


def check(ctx):
    return ctx.require('pawelhuryn', r'DeepSeek V4\.1 Flash 1214 \(max\): 49 for \$3\.25\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)

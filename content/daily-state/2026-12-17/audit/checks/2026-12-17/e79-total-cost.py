import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e79-total-cost', 'artifact': 'episode', 'type': 'number', 'story': 'Requesty benchmark', 'quote': 'fourteen dollars and eighty-six cents total'}


def check(ctx):
    return ctx.require('deepseek', r'DeepSeek V4\.1 Flash 1214 solved.*for \$14\.86 in total')


if __name__ == '__main__':
    run_cli(CLAIM, check)

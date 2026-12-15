import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e101-sol-cost', 'artifact': 'episode', 'type': 'number', 'story': 'DeepSeek Flash', 'quote': 'GPT-6.2 Sol nearly matches Flash at three dollars and eighty-nine cents'}


def check(ctx):
    return ctx.require('pawelhuryn', r'GPT-6\.2 Sol \(xhigh\): 49 for \$3\.89\b', r'DeepSeek V4\.1 Flash 1214 \(max\): 49 for \$3\.25\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e97-liu-role', 'artifact': 'episode', 'type': 'attribution', 'story': 'Open versus closed', 'quote': 'DeepSeek engineer Liu Shengyu'}


def check(ctx):
    return ctx.require('snowden2', r'Liu Shengyu.*a researcher at DeepSeek specializing in kernel development and optimization')


if __name__ == '__main__':
    run_cli(CLAIM, check)

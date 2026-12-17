import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e77-solved', 'artifact': 'episode', 'type': 'number', 'story': 'Requesty benchmark', 'quote': 'DeepSeek V4.1 Flash 1214 solved one hundred thirteen of one hundred twenty-nine tasks'}


def check(ctx):
    return ctx.require('deepseek', r'DeepSeek V4\.1 Flash 1214 solved 113 of (?:the )?129 (?:real Go backend )?tasks')


if __name__ == '__main__':
    run_cli(CLAIM, check)

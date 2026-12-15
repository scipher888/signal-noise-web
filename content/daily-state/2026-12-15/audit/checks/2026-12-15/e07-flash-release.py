import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e07-flash-release', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepSeek Flash', 'quote': 'DeepSeek shipping open-weights V4.1 Flash 1214 trained across Nvidia and Ascend chips'}


def check(ctx):
    return ctx.require('framing', r'DeepSeek ships open-weights V4\.1-Flash-1214 trained across Nvidia and Ascend 950DT')


if __name__ == '__main__':
    run_cli(CLAIM, check)

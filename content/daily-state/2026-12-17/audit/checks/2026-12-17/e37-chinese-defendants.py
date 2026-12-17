import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e37-chinese-defendants', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Four-state lawsuit', 'quote': 'Chinese labs DeepSeek, Alibaba, Moonshot, and Zhipu'}


def check(ctx):
    return ctx.require('four2', r'targets.*Chinese tech companies DeepSeek, Alibaba, Moonshot and Zhipu')


if __name__ == '__main__':
    run_cli(CLAIM, check)

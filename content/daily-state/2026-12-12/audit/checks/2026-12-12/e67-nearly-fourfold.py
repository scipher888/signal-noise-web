import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e67-nearly-fourfold', 'artifact': 'episode', 'type': 'comparison', 'story': 'King of the Infra', 'quote': 'firing nearly four times as many commands'}


def check(ctx):
    return ctx.require('metr', r'GPT-5\.6 Sol ran nearly four times as many commands as the human expert did')


if __name__ == '__main__':
    run_cli(CLAIM, check)

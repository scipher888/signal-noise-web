import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e88-offline-osworld', 'artifact': 'episode', 'type': 'qualifier', 'story': 'DeepSeek Flash', 'quote': 'offline OSWorld V2.1'}


def check(ctx):
    return ctx.require('deepseek', r'OSWorld V2\.1 scores marked with \* are evaluated on the official offline subset')


if __name__ == '__main__':
    run_cli(CLAIM, check)

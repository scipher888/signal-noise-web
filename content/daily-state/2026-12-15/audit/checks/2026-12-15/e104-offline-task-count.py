import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e104-offline-task-count', 'artifact': 'episode', 'type': 'number', 'story': 'DeepSeek Flash', 'quote': 'an eighty-two-task offline OSWorld subset'}


def check(ctx):
    return ctx.require('deepseek', r'OSWorld V2\.1 scores marked with \* are evaluated on the official offline subset \(82 tasks without internet access\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)

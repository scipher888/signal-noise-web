import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e87-headline-scores', 'artifact': 'episode', 'type': 'number', 'story': 'DeepSeek Flash', 'quote': 'reports sixty-one point one on Terminal Bench 4.1 and eighty-three point three on offline OSWorld V2.1'}


def check(ctx):
    return ctx.require('deepseek', r'Terminal Bench 4\.1: 61\.1\b', r'OSWorld V2\.1: 83\.3\*', r'OSWorld V2\.1 scores marked with \* are evaluated on the official offline subset')


if __name__ == '__main__':
    run_cli(CLAIM, check)

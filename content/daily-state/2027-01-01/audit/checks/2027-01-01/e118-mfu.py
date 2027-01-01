import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e118-mfu', 'artifact': 'episode', 'type': 'number', 'story': 'River one', 'quote': 'at fifty-seven point three percent utilization'}


def check(ctx):
    return ctx.require('river', r'River-1-Base sustained 57\.3% BF16-equivalent MFU', note='Company-reported model FLOPs utilization, not generic GPU utilization.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

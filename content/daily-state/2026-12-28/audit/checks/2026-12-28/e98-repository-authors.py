import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e98-repository-authors', 'artifact': 'episode', 'type': 'attribution', 'story': 'Riemann eight K and Qwen', 'quote': 'the actual GitHub repository from researchers Lai Wei, Xiangyu Zou, Linghe Kong, and Weiran Huang'}


def check(ctx):
    return ctx.require('riemann', r'GitHub - waltonfuture/Riemann-8K', r'Lai Wei · Xiangyu Zou · Linghe Kong · Weiran Huang')


if __name__ == '__main__':
    run_cli(CLAIM, check)

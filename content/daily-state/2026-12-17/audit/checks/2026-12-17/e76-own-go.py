import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e76-own-go', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Requesty benchmark', 'quote': 'internal Go backend benchmark'}


def check(ctx):
    return ctx.require('deepseek', r'Requesty Coding Benchmark has 129 tasks taken from real changes to our own Go backend')


if __name__ == '__main__':
    run_cli(CLAIM, check)

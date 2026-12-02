import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e60-turbo-throughput', 'artifact': 'episode', 'type': 'number', 'story': 'Ergo', 'quote': 'a preview Turbo mode hitting two thousand two hundred'}


def check(ctx):
    return ctx.require('amazon', r'In Turbo mode, available in limited preview, Ergo generates 2,200 output tokens per second')


if __name__ == '__main__':
    run_cli(CLAIM, check)

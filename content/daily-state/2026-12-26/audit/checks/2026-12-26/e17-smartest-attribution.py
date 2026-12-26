import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-smartest-attribution', 'artifact': 'episode', 'type': 'comparison', 'story': 'Claude protein data', 'quote': 'calling Opus five point six the smartest model available'}


def check(ctx):
    return ctx.require('opus2', r'Douglas confirmed that the behavior was unintentional', r'He called Opus 5\.6 the smartest model available')


if __name__ == '__main__':
    run_cli(CLAIM, check)

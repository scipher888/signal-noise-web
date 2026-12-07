import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e35-pooled-peer-rate', 'artifact': 'episode', 'type': 'comparison', 'story': 'Writer study', 'quote': 'versus five point eight percent combined across the rest'}


def check(ctx):
    return ctx.require('claude', r'Pooled together, those two Claude models averaged 36\.2%.*compared to 5\.8%.*across the other 13 models combined')


if __name__ == '__main__':
    run_cli(CLAIM, check)

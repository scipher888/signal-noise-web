import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e35-report-date', 'artifact': 'episode', 'type': 'attribution', 'story': 'Silent Earth', 'quote': 'published the Silent Earth experiment yesterday'}


def check(ctx):
    return ctx.require('silent', r'Experiment report · December 14, 2026', note='Yesterday relative to the stated December 15 edition date.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

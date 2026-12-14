import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e102-hidden-benchmarks', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Astra usage limits', 'quote': 'injecting hidden memory benchmarks unasked'}


def check(ctx):
    return ctx.require('simonw', r'hidden memory benchmarks.*(?:unasked|without being asked)|(?:unasked|without being asked).*hidden memory benchmarks')


if __name__ == '__main__':
    run_cli(CLAIM, check)

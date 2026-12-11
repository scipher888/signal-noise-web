import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-production-improvements', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Anthropic risk update', 'quote': 'models have begun producing autonomous improvements good enough for production'}


def check(ctx):
    return ctx.require('anthropic', r'started to see some cases where models develop an improvement on their own from start to finish that’s good enough to be used directly in production')


if __name__ == '__main__':
    run_cli(CLAIM, check)

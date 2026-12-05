import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e07-loss-limits', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic disclosures', 'quote': 'proposed safety limits tied to loss'}


def check(ctx):
    return ctx.require('anthropic', r'adopt “common limits” based on loss and other measurements, and commit not to cross each limit until their ability to understand and monitor AI behavior has reached a particular milestone')


if __name__ == '__main__':
    run_cli(CLAIM, check)

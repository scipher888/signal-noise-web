import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e03-shared-illusion', 'artifact': 'episode', 'type': 'comparison', 'story': 'Overview', 'quote': 'both run into the same comfortable illusion'}


def check(ctx):
    return ctx.need(None, None, 'Editorial analogy, not a factual comparison.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

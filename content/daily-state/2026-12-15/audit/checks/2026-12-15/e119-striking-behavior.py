import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e119-striking-behavior', 'artifact': 'episode', 'type': 'opinion', 'story': 'Silent Earth', 'quote': 'is striking behavior'}


def check(ctx):
    return ctx.need(None, None, 'Subjective reaction.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

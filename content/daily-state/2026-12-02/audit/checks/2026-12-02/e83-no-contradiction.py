import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e83-no-contradiction', 'artifact': 'episode', 'type': 'opinion', 'story': 'Open-weight AI', 'quote': 'is no contradiction'}


def check(ctx):
    return ctx.need(None, None, 'Editorial interpretation of the two deployment approaches.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

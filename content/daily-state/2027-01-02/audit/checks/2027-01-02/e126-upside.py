import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e126-upside', 'artifact': 'episode', 'type': 'opinion', 'story': 'Willison review commentary', 'quote': 'The upside is obvious'}


def check(ctx):
    return ctx.need(None, None, 'Editorial assessment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

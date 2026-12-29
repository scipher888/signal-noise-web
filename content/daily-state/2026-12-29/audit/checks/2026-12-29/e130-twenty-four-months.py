import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e130-twenty-four-months', 'artifact': 'episode', 'type': 'number', 'story': 'Open versus closed', 'quote': 'over the next twenty-four months'}


def check(ctx):
    return ctx.need(None, None, 'This is the commentary’s chosen horizon; the sources do not establish it for this comparison.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e39-mobile-disabled', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Umber Finch', 'quote': 'now disabled pending mobile updates'}


def check(ctx):
    return ctx.require('anthropic', r'Those are also turned off and no longer collecting data', r'Upcoming iOS and Android app updates will remove the related code')


if __name__ == '__main__':
    run_cli(CLAIM, check)

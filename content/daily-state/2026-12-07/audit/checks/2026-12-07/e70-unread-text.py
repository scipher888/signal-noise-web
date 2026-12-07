import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e70-unread-text', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Frontier AI regulation', 'quote': 'that he never read himself'}


def check(ctx):
    return ctx.require('darioamodei', r'I didn’t actually read it myself, precisely because this wasn’t a major effort to pass an actual bill')


if __name__ == '__main__':
    run_cli(CLAIM, check)

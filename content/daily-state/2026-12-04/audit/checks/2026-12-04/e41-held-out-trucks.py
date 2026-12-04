import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e41-held-out-trucks', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Crashtral', 'quote': 'Across held-out truck crashes'}


def check(ctx):
    return ctx.require('mistral', r'Mean relative error over 873 held-out pickup truck crashes')


if __name__ == '__main__':
    run_cli(CLAIM, check)

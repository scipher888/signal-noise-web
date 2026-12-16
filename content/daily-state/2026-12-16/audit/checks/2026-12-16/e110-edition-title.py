import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e110-edition-title', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Edition', 'quote': 'the Daily State of AI for Wednesday, December 16th'}


def check(ctx):
    return ctx.need(None, None, 'Verify name and edition date from publication metadata.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

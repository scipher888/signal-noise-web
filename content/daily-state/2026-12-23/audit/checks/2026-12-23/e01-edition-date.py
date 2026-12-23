import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e01-edition-date', 'artifact': 'episode', 'type': 'number', 'story': 'Daily State of AI', 'quote': 'Daily State of AI for Wednesday, December 23rd, 2026'}


def check(ctx):
    return ctx.need('framing', None, 'The snapshot does not state the episode title and weekday.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

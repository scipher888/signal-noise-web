import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e83-sunday-edition', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Edition', 'quote': 'Daily State of AI for Sunday'}


def check(ctx):
    return ctx.require('framing', r'Daily State of AI for Sunday\b', note='The scan text does not identify the edition by weekday.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

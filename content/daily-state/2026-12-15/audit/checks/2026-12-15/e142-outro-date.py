import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e142-outro-date', 'artifact': 'episode', 'type': 'number', 'story': 'Daily State of AI', 'quote': 'the Daily State of AI for Tuesday, December 15th'}


def check(ctx):
    return ctx.need('framing', None, 'The scan text does not confirm the episode’s date and weekday.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

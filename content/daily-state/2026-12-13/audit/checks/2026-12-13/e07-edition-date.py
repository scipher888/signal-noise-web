import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e07-edition-date', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Daily State of AI', 'quote': 'Daily State of AI for Sunday, December 13th, 2026'}


def check(ctx):
    return ctx.need('framing', ctx.find('framing', r'/2026-12-13/'), 'The scan path suggests the date but does not establish the episode title and weekday.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

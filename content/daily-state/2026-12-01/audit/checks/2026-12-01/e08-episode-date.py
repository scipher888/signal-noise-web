import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e08-episode-date', 'artifact': 'episode', 'type': 'number', 'story': 'Daily State of AI', 'quote': 'Tuesday, December 1st, 2026'}


def check(ctx):
    return ctx.need(None, None, 'The scan URL has a date, but no source sentence verifies the episode date and weekday.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

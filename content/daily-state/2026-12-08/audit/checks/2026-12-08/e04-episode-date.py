import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e04-episode-date', 'artifact': 'episode', 'type': 'number', 'story': 'Daily State of AI', 'quote': 'Tuesday, December 8th, 2026'}


def check(ctx):
    return ctx.need(None, None, 'The source sentences do not state the episode date and weekday together.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

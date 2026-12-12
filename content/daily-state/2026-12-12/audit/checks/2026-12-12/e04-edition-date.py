import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e04-edition-date', 'artifact': 'episode', 'type': 'number', 'story': 'Daily State of AI', 'quote': 'Saturday, December 12th, 2026'}


def check(ctx):
    return ctx.need(None, None, 'The sources date the stories, not the edition.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e125-edition-signoff-date', 'artifact': 'episode', 'type': 'number', 'story': 'Edition', 'quote': 'Daily State of AI for Sunday, December twenty-seventh'}


def check(ctx):
    return ctx.need(None, None, 'No supplied source explicitly dates this edition and gives its weekday.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

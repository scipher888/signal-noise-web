import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e02-edition-date', 'artifact': 'episode', 'type': 'number', 'story': 'Edition', 'quote': 'Friday, January first, twenty twenty-seven'}


def check(ctx):
    return ctx.need('chatgpt2', ctx.find('chatgpt2', r'commented on Jan 1, 2027'), 'A comment date does not establish the edition date or weekday.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

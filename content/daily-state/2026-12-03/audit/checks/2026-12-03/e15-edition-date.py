import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e15-edition-date', 'artifact': 'episode', 'type': 'number', 'story': 'Edition date', 'quote': 'Thursday, December 3rd, 2026'}


def check(ctx):
    return ctx.need('binji_x', ctx.find('binji_x', r'Happy Thursday!'), 'A weekday greeting does not establish the edition date.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

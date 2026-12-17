import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e01-date', 'artifact': 'episode', 'type': 'number', 'story': 'Daily State of AI', 'quote': 'Thursday, December 17th, 2026'}


def check(ctx):
    return ctx.need('four2', ctx.find('four2', r'on Wednesday') , 'The preceding Wednesday is consistent with the date, but the source does not establish the episode date.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

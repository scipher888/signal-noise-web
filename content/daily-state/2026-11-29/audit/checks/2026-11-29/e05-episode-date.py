import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e05-episode-date', 'artifact': 'episode', 'type': 'number', 'story': 'Episode identification', 'quote': 'This is the Daily State of AI for Sunday, November 29th, 2026'}


def check(ctx):
    return ctx.need('fadyeid', ctx.find('fadyeid', r'Artificial Intelligence Daily News.*Sunday, November 29, 2026'), 'The digest bears that date but does not identify this episode.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

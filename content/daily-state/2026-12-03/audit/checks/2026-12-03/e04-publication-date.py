import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e04-publication-date', 'artifact': 'episode', 'type': 'number', 'story': 'Industry warning', 'quote': 'December 2nd'}


def check(ctx):
    return ctx.need('pqc', ctx.find('pqc', r'December 02, 2026'), 'This is the federal release date, not timestamp evidence for the company posts.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

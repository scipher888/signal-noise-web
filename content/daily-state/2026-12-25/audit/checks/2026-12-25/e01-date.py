import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e01-date', 'artifact': 'episode', 'type': 'number', 'story': 'Intro', 'quote': 'Friday, December 25th, 2026'}


def check(ctx):
    q = ctx.find('openai2', r'Dec 25, 2026, 05:27 UTC')
    return ctx.need('openai2', q, 'The timestamp dates the Dealroom article, not the episode.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

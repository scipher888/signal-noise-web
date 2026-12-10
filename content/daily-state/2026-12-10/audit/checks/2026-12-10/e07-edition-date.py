import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e07-edition-date', 'artifact': 'episode', 'type': 'number', 'story': 'Edition date', 'quote': 'Thursday, December 10th, 2026'}


def check(ctx):
    return ctx.need('framing', None, 'The date is in the snapshot URL, not an edition-date sentence in the source text.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e56-deep-reviews', 'artifact': 'episode', 'type': 'number', 'story': 'METR control report', 'quote': 'humans deeply inspect just nine hundred to fifteen hundred transcripts'}


def check(ctx):
    return ctx.require('metr2', r'humans review ~900[–-]1,500 transcripts per month in any depth')


if __name__ == '__main__':
    run_cli(CLAIM, check)

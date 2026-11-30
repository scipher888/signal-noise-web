import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-redraw', 'artifact': 'episode', 'type': 'attribution', 'story': 'Bottega', 'quote': 'it discards the transcript and redraws the screen straight from app state'}


def check(ctx):
    return ctx.require('bottega', r'screen is rebuilt and the record\s+dropped', r'each app.s window drawn from that state')


if __name__ == '__main__':
    run_cli(CLAIM, check)

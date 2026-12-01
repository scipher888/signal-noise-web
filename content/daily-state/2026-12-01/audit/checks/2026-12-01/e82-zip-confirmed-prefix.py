import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e82-zip-confirmed-prefix', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Truss', 'quote': 'ZIP extraction reporting exact confirmed counts on mid-stream failures'}


def check(ctx):
    return ctx.require('btaylor', r'If extraction fails halfway through, the reported file and byte counts cover exactly the prefix whose publication was confirmed')


if __name__ == '__main__':
    run_cli(CLAIM, check)

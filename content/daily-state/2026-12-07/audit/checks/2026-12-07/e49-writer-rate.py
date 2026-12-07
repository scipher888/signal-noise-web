import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e49-writer-rate', 'artifact': 'episode', 'type': 'number', 'story': 'Writer study', 'quote': 'zero point seven percent'}


def check(ctx):
    return ctx.require('claude', r'Writer Palmyra-X6\s*(?:\(0\.7%\)|Cls\s+1\s+0\.7%\s*\[)')


if __name__ == '__main__':
    run_cli(CLAIM, check)

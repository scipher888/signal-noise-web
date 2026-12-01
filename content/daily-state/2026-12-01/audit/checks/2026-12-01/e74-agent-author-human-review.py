import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e74-agent-author-human-review', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Truss', 'quote': 'assuming agents write the code while humans inspect contracts'}


def check(ctx):
    return ctx.require('btaylor', r'Truss, in contrast, assumes code is no longer written by hand, but instead written by AI agents', r'Optimize for human verification', r'A contract specifies data structures and functions along with their formally verified behaviors', note='Human inspection is a design emphasis, not a mandatory workflow demonstrated by the README.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

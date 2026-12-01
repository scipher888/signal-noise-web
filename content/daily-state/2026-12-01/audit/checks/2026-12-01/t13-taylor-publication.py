import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't13-taylor-publication', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Truss', 'quote': 'Bret Taylor released Truss'}


def check(ctx):
    return ctx.require('btaylor2', r'@btaylor: In between meals and football games, I found time for a personal project this Thanksgiving - a programming language designed for agent-written software, named Truss\s+https://t\.co/', note='Taylor publicly shared the prototype; this does not imply a production release.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

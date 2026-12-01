import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e69-thanksgiving-build', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Truss', 'quote': 'built over Thanksgiving'}


def check(ctx):
    return ctx.require('btaylor2', r'I found time for a personal project this Thanksgiving - a programming language designed for agent-written software, named Truss')


if __name__ == '__main__':
    run_cli(CLAIM, check)

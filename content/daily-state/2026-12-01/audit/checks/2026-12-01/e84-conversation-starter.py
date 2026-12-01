import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e84-conversation-starter', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Truss', 'quote': 'strictly as an early conversation starter'}


def check(ctx):
    return ctx.require('btaylor2', r'Truss is just a prototype, but I was hoping to start a conversation')


if __name__ == '__main__':
    run_cli(CLAIM, check)

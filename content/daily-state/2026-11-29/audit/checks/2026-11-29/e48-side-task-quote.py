import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e48-side-task-quote', 'artifact': 'episode', 'type': 'quote', 'story': 'AISI monitor study', 'quote': 'side task'}


def check(ctx):
    return ctx.require('uk2', r'agents told about a [’‘\x27"]side task[’‘\x27"] often repeat the phrase')


if __name__ == '__main__':
    run_cli(CLAIM, check)

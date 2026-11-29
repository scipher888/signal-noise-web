import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e46-artificial-clues', 'artifact': 'episode', 'type': 'qualifier', 'story': 'AISI monitor study', 'quote': 'Synthetic transcripts often leak artificial clues'}


def check(ctx):
    return ctx.require('uk2', r'in our testing, agents told about a .side task. often repeat the phrase in their reasoning, and monitors cite this when flagging')


if __name__ == '__main__':
    run_cli(CLAIM, check)

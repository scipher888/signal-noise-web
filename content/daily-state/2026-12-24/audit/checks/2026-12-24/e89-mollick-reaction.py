import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e89-mollick-reaction', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM-1 retrospective', 'quote': 'Ethan Mollick called the emergence unsurprising'}


def check(ctx):
    return ctx.require('emollick', r'not that surprising as an emergent event for those of us who have played with LLMs a lot')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e66-hardware-replies', 'artifact': 'episode', 'type': 'attribution', 'story': 'Chip export controls', 'quote': 'Hardware specialists pushed back in the replies, noting China holds only six advanced ASML lithography tools and struggles on leading-edge logic'}


def check(ctx):
    return ctx.need('ramez', None, 'No replies with these statements or evidence of the commenters’ expertise are supplied.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

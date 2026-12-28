import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e116-right-boundary', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude Desktop device check', 'quote': 'Bobopig draws the exact right boundary'}


def check(ctx):
    return ctx.need('bobopig57', ctx.find('bobopig57', r'I draw the line at a chat app'), 'The source establishes the boundary he draws, not that it is correct.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

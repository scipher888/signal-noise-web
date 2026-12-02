import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e84-machine-room-ends', 'artifact': 'episode', 'type': 'opinion', 'story': 'Open-weight AI', 'quote': 'Open AI now serves both ends of the machine room'}


def check(ctx):
    return ctx.need(None, None, 'This is an editorial metaphor; “Open AI” is also ambiguous with the company name.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

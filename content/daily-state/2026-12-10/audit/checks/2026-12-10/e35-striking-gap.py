import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e35-striking-gap', 'artifact': 'episode', 'type': 'opinion', 'story': 'Heavy workloads', 'quote': 'Just as striking is the gap between routine chats and heavy workloads'}


def check(ctx):
    return ctx.need(None, None, 'Whether the gap is striking is subjective.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

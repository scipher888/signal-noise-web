import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't15-chats-not-read', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Umber Finch fraud test', 'quote': 'without reading chats'}


def check(ctx):
    return ctx.require('anthropic', r'The test did not read your chats, documents, or anything you typed', note='Company report about this test.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e43-chat-document-access', 'artifact': 'episode', 'type': 'attribution', 'story': 'Umber Finch', 'quote': 'stressed chats and documents were never read'}


def check(ctx):
    return ctx.require('anthropic', r'The test did not read your chats, documents, or anything you typed', note='Company statement about this test, not a general promise about the app.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

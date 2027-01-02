import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e101-deletion-period', 'artifact': 'episode', 'type': 'number', 'story': 'Grok terms', 'quote': 'queue Private Chats for deletion within thirty days'}


def check(ctx):
    return ctx.support_or_contradict('grok5', r'Private Chat.*queued for deletion within 30 days\b', r'Private Chat and User Content that you request to be deleted will be queued for deletion, which may take up to 30 days, except as required by law', 'Up to 30 days refers to deletion, with a legal exception, not a deadline to queue chats.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e98-defenses', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok terms', 'quote': 'Defenders and the agreement itself point out that users retain ownership, logged-in accounts can opt out of training and queue Private Chats for deletion within thirty days, and business or API workloads fall under separate enterprise terms'}


def check(ctx):
    q = ctx.find('grok5', r'Private Chat and User Content that you request to be deleted will be queued for deletion, which may take up to 30 days, except as required by law')
    return ctx.fail('grok5', q, 'The 30-day language is qualified and concerns deletion, not the time to enter the queue. The agreement is not evidence that defenders made every point.') if q else ctx.need('grok5', q, 'Check the terms and identify the defenders’ statements.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

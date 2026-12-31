import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e78-umber-finch-response', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude telemetry', 'quote': 'the company says its patched Umber Finch test never read chats and deleted collected records'}


def check(ctx):
    return ctx.need('gadi_neelesh', ctx.find('gadi_neelesh', r'Anthropic says it was a fraud prevention test affecting fewer than 10%'), 'The supplied summary does not establish the patch, no-chat-read statement, or deletion of records.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e79-never-read-chats', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Claude telemetry', 'quote': 'never read chats'}


def check(ctx):
    return ctx.need('gadi_neelesh', ctx.find('gadi_neelesh', r'Anthropic says it was a fraud prevention test'), 'No supplied company statement confirms this about Umber Finch. The separate Sift sample cannot answer it.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

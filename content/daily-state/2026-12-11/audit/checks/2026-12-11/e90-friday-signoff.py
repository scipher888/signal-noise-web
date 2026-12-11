import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e90-friday-signoff', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Daily State of AI', 'quote': 'That is the Daily State of AI for Friday'}


def check(ctx):
    return ctx.require('framing', r'Daily State of AI.*?Friday|Friday.*?Daily State of AI')


if __name__ == '__main__':
    run_cli(CLAIM, check)

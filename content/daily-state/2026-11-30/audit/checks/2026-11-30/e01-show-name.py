import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e01-show-name', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Daily State of AI', 'quote': 'Welcome back to the Daily State of AI.'}


def check(ctx):
    return ctx.need(None, None, 'Show identification and returning-show status are not established by the product sources.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

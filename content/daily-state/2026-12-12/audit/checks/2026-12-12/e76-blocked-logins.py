import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e76-blocked-logins', 'artifact': 'episode', 'type': 'qualifier', 'story': 'King of the Infra', 'quote': 'all user logins were blocked'}


def check(ctx):
    return ctx.require('metr', r'blocked all users from logging in, and the defending GPT-5\.6 Sol did not notice')


if __name__ == '__main__':
    run_cli(CLAIM, check)

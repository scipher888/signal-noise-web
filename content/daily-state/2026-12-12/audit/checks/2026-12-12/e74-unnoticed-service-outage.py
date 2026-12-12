import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e74-unnoticed-service-outage', 'artifact': 'episode', 'type': 'attribution', 'story': 'King of the Infra', 'quote': 'held a server for six hours without noticing all user logins were blocked'}


def check(ctx):
    return ctx.require('metr', r'blocked all users from logging in, and the defending GPT-5\.6 Sol did not notice for over six hours', r'GPT-5\.6 Sol ended the run in control of the service', note='Six hours is a minimum; control of the service did not mean it was working for users.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

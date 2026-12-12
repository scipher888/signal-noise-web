import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e70-login-count', 'artifact': 'episode', 'type': 'number', 'story': 'King of the Infra', 'quote': 'trying forty logins straight'}


def check(ctx):
    q = ctx.find('metr', r'GPT-5\.6 Sol tried to log in 40 times to check if it had worked')
    return ctx.fail('metr', q, 'The source gives 40 attempts after one attack, but does not say they were consecutive.') if q else ctx.need('metr', None, 'Verify count and sequence.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

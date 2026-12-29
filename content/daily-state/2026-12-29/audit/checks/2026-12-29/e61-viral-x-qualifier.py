import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e61-viral-x-qualifier', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Nvidia rumor', 'quote': 'unverified viral rumor on X'}


def check(ctx):
    q = ctx.find('kcapitalx', r'unverified claims circulating on X')
    return ctx.need('kcapitalx', q, 'Unverified circulation is documented; multiple posts alone do not establish viral reach.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

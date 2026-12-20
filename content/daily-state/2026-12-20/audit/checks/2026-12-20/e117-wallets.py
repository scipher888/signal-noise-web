import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e117-wallets', 'artifact': 'episode', 'type': 'opinion', 'story': 'API costs and quotas', 'quote': 'developers are right to vote with their wallets'}


def check(ctx):
    return ctx.need(None, None, 'Normative purchasing advice.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e113-wallet-test', 'artifact': 'episode', 'type': 'opinion', 'story': 'AI household spending', 'quote': "Nan Deng's skepticism about multi-subscription wallets is the right test to watch"}


def check(ctx):
    return ctx.need('a16z', ctx.find('a16z', r'does PNC see those households spending more in total, or mostly splitting the same ~\$30 across vendors'), 'Whether this is the right test is a judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

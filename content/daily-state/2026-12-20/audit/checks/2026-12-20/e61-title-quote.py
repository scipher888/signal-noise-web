import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e61-title-quote', 'artifact': 'episode', 'type': 'quote', 'story': 'BSD preprint', 'quote': 'The rank conjecture of Birch and Swinnerton-Dyer for elliptic curves over the rationals'}


def check(ctx):
    return ctx.require('openai', r'The rank conjecture of Birch and Swinnerton-Dyer for elliptic curves over ℚ', note='The spoken title renders ℚ as “the rationals.”')


if __name__ == '__main__':
    run_cli(CLAIM, check)

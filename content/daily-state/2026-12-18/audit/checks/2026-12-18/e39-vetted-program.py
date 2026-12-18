import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e39-vetted-program', 'artifact': 'episode', 'type': 'qualifier', 'story': 'NemoChonks', 'quote': 'a vetted partner cyber program'}


def check(ctx):
    return ctx.require('mistral', r'vetted partners.*Cyber Program requiring a Know Your Customer \(KYC\) process')


if __name__ == '__main__':
    run_cli(CLAIM, check)

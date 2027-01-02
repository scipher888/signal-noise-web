import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e77-reported-weaknesses', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Willison review', 'quote': 'after newly found cryptographic weaknesses'}


def check(ctx):
    return ctx.require('simonw', r'On December 5th.*in recent months.*found weaknesses in some of the cryptography', r'On December 30th.*NSA.*accelerated timeline', note='Checks the order of published reports, not whether the weaknesses exist.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

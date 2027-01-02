import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e74-nsa-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'Willison review', 'quote': 'December thirtieth NSA warnings urging faster post-quantum migration after newly found cryptographic weaknesses'}


def check(ctx):
    return ctx.require('simonw', r'On December 30th we finally got some more detail from the NSA,.*should be migrated to PQC on an accelerated timeline', r'On December 5th.*joint statement on recent advances in cryptography where they stated that in recent months.*found weaknesses', note='Supports the chronology as reported, not an NSA confirmation of the underlying discoveries.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

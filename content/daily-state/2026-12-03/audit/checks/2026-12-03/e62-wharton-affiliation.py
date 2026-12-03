import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e62-wharton-affiliation', 'artifact': 'episode', 'type': 'attribution', 'story': 'Capability debate', 'quote': 'Wharton professor Ethan Mollick'}


def check(ctx):
    return ctx.require('emollick', r'AFFILIATION NOTE \(scan\): Wharton professor and independent AI commentator')


if __name__ == '__main__':
    run_cli(CLAIM, check)

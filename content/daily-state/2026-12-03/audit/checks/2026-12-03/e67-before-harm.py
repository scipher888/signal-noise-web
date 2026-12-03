import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e67-before-harm', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Capability debate', 'quote': 'this cryptographic warning arrived before real-world harm occurred'}


def check(ctx):
    return ctx.require('emollick', r'Now the crypto announcement before any harm done', note='Supports what Mollick argued, not independent verification that no harm occurred.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

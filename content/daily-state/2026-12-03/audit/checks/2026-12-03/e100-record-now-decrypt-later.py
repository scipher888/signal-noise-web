import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e100-record-now-decrypt-later', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Migration priorities', 'quote': 'traffic recorded now can be decrypted later'}


def check(ctx):
    return ctx.require('pqc2', r'Traffic recorded today can be decrypted later by a quantum computer', note='Applies to the vulnerable key exchanges discussed, not all recorded traffic.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

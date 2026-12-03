import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e21-current-cryptography', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Public review', 'quote': 'some cryptography in use today'}


def check(ctx):
    return ctx.require('pqc', r'disclosed discoveries that impact the security of some cryptography currently in use')


if __name__ == '__main__':
    run_cli(CLAIM, check)

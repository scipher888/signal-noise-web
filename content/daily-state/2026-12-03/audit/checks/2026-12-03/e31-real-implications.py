import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e31-real-implications', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Federal statement', 'quote': 'with real implications for current digital security'}


def check(ctx):
    return ctx.require('pqc', r'have real implications for the digital security systems', r'impact the security of some cryptography currently in use')


if __name__ == '__main__':
    run_cli(CLAIM, check)

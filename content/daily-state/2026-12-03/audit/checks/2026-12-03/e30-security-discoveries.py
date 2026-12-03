import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e30-security-discoveries', 'artifact': 'episode', 'type': 'attribution', 'story': 'Federal statement', 'quote': 'U.S. companies disclosed discoveries with real implications for current digital security'}


def check(ctx):
    return ctx.require('pqc', r'American SI companies have disclosed discoveries that impact the security of some cryptography currently in use')


if __name__ == '__main__':
    run_cli(CLAIM, check)

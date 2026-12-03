import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't11-hybrid-x25519', 'artifact': 'takeaways', 'type': 'number', 'story': 'Hybrid TLS fallback', 'quote': 'X25519'}


def check(ctx):
    return ctx.require('pqc2', r'support hybrid X25519(?=MLKEM768\b)')


if __name__ == '__main__':
    run_cli(CLAIM, check)

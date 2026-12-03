import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't12-hybrid-ml-kem-768', 'artifact': 'takeaways', 'type': 'number', 'story': 'Hybrid TLS fallback', 'quote': 'ML-KEM 768'}


def check(ctx):
    return ctx.require('pqc2', r'support hybrid X25519MLKEM768\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)

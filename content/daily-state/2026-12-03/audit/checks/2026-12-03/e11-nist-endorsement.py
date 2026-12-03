import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e11-nist-endorsement', 'artifact': 'episode', 'type': 'attribution', 'story': 'Industry warning', 'quote': 'They urged organizations to move to NIST post-quantum cryptography standards as fast as possible'}


def check(ctx):
    return ctx.require('anthropicai', r'We strongly support the guidance issued by the U\.S\. government urging organizations to move to the algorithms in the National Institute of Standards and Technology \(NIST\) Post-Quantum Cryptography \(PQC\) standards and to accelerate the migration as soon as possible', note='The companies endorsed the government’s urgent recommendation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

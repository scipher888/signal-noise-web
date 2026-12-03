import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't08-open-source-prober', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Hybrid TLS fallback', 'quote': 'open-source post-quantum audit skill and TLS prober'}


def check(ctx):
    return ctx.require('pqc2', r'An agent skill \(SKILL\.md\) and read-only TLS prober.*Post-Quantum Cryptography', r'Licensed under the MIT License')


if __name__ == '__main__':
    run_cli(CLAIM, check)

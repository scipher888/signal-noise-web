import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e99-upgrade-today', 'artifact': 'episode', 'type': 'opinion', 'story': 'Migration priorities', 'quote': 'TLS and SSH key exchange need upgrades today because traffic recorded now can be decrypted later.'}


def check(ctx):
    return ctx.need('pqc2', ctx.find('pqc2', r'Traffic recorded today can be decrypted later by a quantum computer'), 'The README recommends urgency; whether upgrades are needed today depends on exposure and data lifetime.')


if __name__ == '__main__':
    run_cli(CLAIM, check)

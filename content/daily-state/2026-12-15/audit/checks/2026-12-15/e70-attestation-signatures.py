import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e70-attestation-signatures', 'artifact': 'episode', 'type': 'attribution', 'story': 'Human Understanding', 'quote': 'requires workload owners to sign safety-case attestations'}


def check(ctx):
    q = ctx.find('openai22', r'we ask workload owners to make the following attestation')
    return ctx.fail('openai22', q, 'Making an attestation is described; a mandatory signature is not.') if q else ctx.need('openai22', None, 'Verify the claimed signature requirement.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
